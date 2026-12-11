#!/usr/bin/env python3
"""Rebuild the twikoo TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'twikoo'; APP_ID = 'twikoo-fe2131art'; VERSION = '2.0.20'
HOST_PORT = 18526; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/twikoojs/twikoo'; OFFICIAL_URL = 'https://github.com/twikoojs/twikoo'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = " Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data, and no data is shared with third parties except as stated in the third-party API disclosure below. Data is retained until the user deletes it in the application or uninstalls with data deletion; users can access, correct and delete their data through the application and the NAS file manager, which is also the deletion channel. Security measures: keep the NAS and this application updated and use it on a trusted network as described above. Licence: packaged unmodified from the official upstream Docker image under the MIT licence; the full licence text is in the public source repository (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party connection disclosure: by default the server sends nothing out, with no analytics or telemetry, and image upload refuses to run until an image host is configured. The widget in visitors' browsers loads avatars from weavatar.com (and thirdqq.qlogo.cn for QQ mail) and the frontend bundle is normally loaded from cdn.jsdelivr.net unless self-hosted. SMTP email, Akismet, Tencent Cloud TMS, Turnstile, Geetest, LLM or Jev moderation, image hosting (7bu.top, s.ee, LskyPro, PicList, EasyImage, Chevereto, S3), NSFW checks and admin notifications (ServerChan, PushPlus, DingTalk, WeCom, Bark, Telegram, Feishu, Discord, webhook and other pushoo channels) only connect if an administrator configures them. No fixed default credentials: upstream sets no administrator password, so a random one is generated on first start into data/initial-credentials.txt in the app data folder and set through a loopback-only server before the published port serves. Plain HTTP, trusted LAN only; put it behind an HTTPS reverse proxy for a public website. Root-start exemption: the wrapper must start as root to chown the TOS data folder to the node user and generate and set the first-start administrator password via a loopback-only server; it then drops privileges and the server runs as the unprivileged node user (uid 1000)."
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": ['Utilities'],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str): data = data.encode("utf-8")
                    info = tarfile.TarInfo(name); info.size = len(data)
                    info.mtime = 0; info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{APP_ID}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(platform, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()
