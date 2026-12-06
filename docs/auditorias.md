# Textos para las auditorías y fichas de las apps

Revísalos y ajústalos antes de enviarlos: tienen que describir exactamente cómo usas la app. Los formularios están en inglés, así que los textos también.

---

## YouTube: *YouTube API Services – Audit and Quota Extension Form*

**Purpose / How does your app use YouTube API Services?**
> Vice Reactions Publisher is a private, single-user desktop tool used only by the owner of the YouTube channel "Vice Reactions". It uploads short vertical videos (YouTube Shorts) that the owner has already edited and manually approved, using `videos.insert` with the `youtube.upload` scope. It uploads at most 2 videos per day to the owner's own channel. It has no other users, it does not read, store or display data from other channels, and it is not offered to the public.

**Which API services / scopes?**
> YouTube Data API v3, `videos.insert` only. Scope: `https://www.googleapis.com/auth/youtube.upload`.

**Data handling**
> OAuth tokens are stored locally on the owner's computer and are never shared or transmitted to third parties. The app does not collect personal data from any user.

**Expected quota**
> About 2 uploads per day (~3,200 units/day). The default 10,000-unit quota is enough; we only request the audit so that uploaded videos are not locked as private.

**Content**
> Short commentary and reaction clips about the video game GTA VI, with credit and a link to the original creator in every video.

---

## TikTok: ficha de la app (Manage apps)

**App name:** Vice Reactions Publisher
**Category:** Entertainment / Social
**Description (≤120 caracteres):**
> Desktop tool that lets the Vice Reactions account upload its own edited short videos to TikTok.

**Products and scopes, with their justification:**
- *Login Kit* (`user.info.basic`): identify the creator's own account.
- *Content Posting API* (`video.upload`, `video.publish`): upload the creator's own short videos, which the creator reviews and approves before posting.

**Demo video (lo pide la revisión):** graba la pantalla mientras ejecutas `python scripts/auth.py tiktok` (se ve el inicio de sesión y la aceptación) y después `python scripts/publish.py run --only tiktok --limit 1`, y enseña el vídeo que llega a TikTok.

---

## Política de privacidad (URL pública que piden TikTok y Meta)

> **Privacy Policy – Vice Reactions Publisher**
> Vice Reactions Publisher is a personal tool used only by the owner of the Vice Reactions accounts to publish their own videos on YouTube, TikTok, Instagram and Facebook.
> **Data we access:** only the access tokens of the owner's own accounts, granted through each platform's official authorization. We access basic profile information (account name and id) solely to confirm the correct account.
> **Storage:** tokens are stored locally on the owner's computer. They are never sold, shared or transmitted to third parties.
> **Other users:** the app has no other users and does not collect data from viewers or other accounts.
> **Deletion:** access can be revoked at any time from each platform's settings; local tokens are deleted on request.
> **Contact:** (your email)

## Términos del servicio

> **Terms of Service – Vice Reactions Publisher**
> This app is a private tool operated by the owner of the Vice Reactions channel to upload their own content. It is not offered to third parties. Use of each platform is subject to that platform's own terms (YouTube, TikTok, Meta). Content published through the app is the responsibility of the channel owner, who credits the original creators in every video. The app is provided as-is.

**Dónde alojarlos:** cualquier página pública y gratuita vale: Google Sites, una página de Notion compartida o GitHub Pages. Pega las dos URLs en las fichas de TikTok y de Meta.
