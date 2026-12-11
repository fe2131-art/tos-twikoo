# twikoo for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for twikoo 2.0.20,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/twikoojs/twikoo
Help / documentation: https://github.com/twikoojs/twikoo
Publisher: fe2131-art

## Package contents

The submitted package (`twikoo-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `twikoo-fe2131art.lang`, `twikoo-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data, and no data is shared with third parties except as stated in the third-party API disclosure below. Data is retained until the user deletes it in the application or uninstalls with data deletion; users can access, correct and delete their data through the application and the NAS file manager, which is also the deletion channel. Security measures: keep the NAS and this application updated and use it on a trusted network as described above. Licence: packaged unmodified from the official upstream Docker image under the MIT licence; the full licence text is in the public source repository (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party connection disclosure: by default the server sends nothing out, with no analytics or telemetry, and image upload refuses to run until an image host is configured. The widget in visitors' browsers loads avatars from weavatar.com (and thirdqq.qlogo.cn for QQ mail) and the frontend bundle is normally loaded from cdn.jsdelivr.net unless self-hosted. SMTP email, Akismet, Tencent Cloud TMS, Turnstile, Geetest, LLM or Jev moderation, image hosting (7bu.top, s.ee, LskyPro, PicList, EasyImage, Chevereto, S3), NSFW checks and admin notifications (ServerChan, PushPlus, DingTalk, WeCom, Bark, Telegram, Feishu, Discord, webhook and other pushoo channels) only connect if an administrator configures them. No fixed default credentials: upstream sets no administrator password, so a random one is generated on first start into data/initial-credentials.txt in the app data folder and set through a loopback-only server before the published port serves. Plain HTTP, trusted LAN only; put it behind an HTTPS reverse proxy for a public website. Root-start exemption: the wrapper must start as root to chown the TOS data folder to the node user and generate and set the first-start administrator password via a loopback-only server; it then drops privileges and the server runs as the unprivileged node user (uid 1000).

## Licence

Upstream licence: MIT
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party connection disclosure: by default the server sends nothing out, with no analytics or telemetry, and image upload refuses to run until an image host is configured. The widget in visitors' browsers loads avatars from weavatar.com (and thirdqq.qlogo.cn for QQ mail) and the frontend bundle is normally loaded from cdn.jsdelivr.net unless self-hosted. SMTP email, Akismet, Tencent Cloud TMS, Turnstile, Geetest, LLM or Jev moderation, image hosting (7bu.top, s.ee, LskyPro, PicList, EasyImage, Chevereto, S3), NSFW checks and admin notifications (ServerChan, PushPlus, DingTalk, WeCom, Bark, Telegram, Feishu, Discord, webhook and other pushoo channels) only connect if an administrator configures them. No fixed default credentials: upstream sets no administrator password, so a random one is generated on first start into data/initial-credentials.txt in the app data folder and set through a loopback-only server before the published port serves. Plain HTTP, trusted LAN only; put it behind an HTTPS reverse proxy for a public website.
