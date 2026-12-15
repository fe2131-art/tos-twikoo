# twikoo for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for twikoo 2.0.20-1,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/twikoojs/twikoo
Help / documentation: https://github.com/twikoojs/twikoo
Source repository: https://github.com/fe2131-art/tos-twikoo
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

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-twikoo#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the MIT licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-twikoo (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party connection disclosure: by default the server sends nothing out, with no analytics or telemetry, and image upload refuses to run until an image host is configured. The widget in visitors' browsers loads avatars from weavatar.com (and thirdqq.qlogo.cn for QQ mail) and the frontend bundle is normally loaded from cdn.jsdelivr.net unless self-hosted. SMTP email, Akismet, Tencent Cloud TMS, Turnstile, Geetest, LLM or Jev moderation, image hosting (7bu.top, s.ee, LskyPro, PicList, EasyImage, Chevereto, S3), NSFW checks and admin notifications (ServerChan, PushPlus, DingTalk, WeCom, Bark, Telegram, Feishu, Discord, webhook and other pushoo channels) only connect if an administrator configures them. No fixed default credentials: upstream sets no administrator password, so a random one is generated on first start into data/initial-credentials.txt in the app data folder and set through a loopback-only server before the published port serves. Plain HTTP, trusted LAN only; put it behind an HTTPS reverse proxy for a public website.

## Licence

Upstream licence: MIT
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party connection disclosure: by default the server sends nothing out, with no analytics or telemetry, and image upload refuses to run until an image host is configured. The widget in visitors' browsers loads avatars from weavatar.com (and thirdqq.qlogo.cn for QQ mail) and the frontend bundle is normally loaded from cdn.jsdelivr.net unless self-hosted. SMTP email, Akismet, Tencent Cloud TMS, Turnstile, Geetest, LLM or Jev moderation, image hosting (7bu.top, s.ee, LskyPro, PicList, EasyImage, Chevereto, S3), NSFW checks and admin notifications (ServerChan, PushPlus, DingTalk, WeCom, Bark, Telegram, Feishu, Discord, webhook and other pushoo channels) only connect if an administrator configures them. No fixed default credentials: upstream sets no administrator password, so a random one is generated on first start into data/initial-credentials.txt in the app data folder and set through a loopback-only server before the published port serves. Plain HTTP, trusted LAN only; put it behind an HTTPS reverse proxy for a public website.
