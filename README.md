# LightStack Addons

[简体中文](README.zh-CN.md) · [Schema](schema.json) · [Examples](examples/index.json)

The official [LightStack](https://github.com/aki-colt/lightstack) [index](index.json) for independent themes and Lua sources. From 0.0.2, choose **Settings → Themes → Browse themes** to install [Hakugyokurou](https://github.com/aki-colt/lightstack-hakugyokurou-theme), a free unofficial Touhou Project fan theme. To install offline, download the theme ZIP from its [release](https://github.com/aki-colt/lightstack-hakugyokurou-theme/releases/latest) and choose **Install from ZIP**.

Only metadata lives here. Desktop installs stay on the device. Browser installs belong to your account on the server. The examples contain test data. The [Playnite submission model](https://github.com/JosefNemec/PlayniteAddonDatabase) inspired the separation of catalog and releases.

## Submit a change

1. Publish an independently versioned package, preview JPEG and icon in your own repository. Pin each URL to a full commit on raw.githubusercontent.com and record the lowercase SHA-256 of those exact bytes. Keep files at the repository root. Retain the previous version for recovery.
2. Open a pull request changing only the entry in `index.json`. Use a permanent reverse-domain ID. Include author, repository, changelog, capability and permission declarations. Increase the three-part version on every change. Compatibility uses inclusive lower and exclusive upper bounds for both LightStack and the extension API. Clients without the required capability must not install a package.
3. Reviewers verify namespace ownership, provenance, rights, hashes, sizes and behavior with disposable data. Inspect code and network grants separately for Lua. Source listings grant no execution or network permission. The initial client only installs reviewed data-only themes.
4. Run `python -m pip install jsonschema==4.25.1`, `python -B validate.py` and `python -B -m unittest`. CI checks declarations and the previous revision offline without fetching packages. Require independent approval before merging. Treat changes to this validator or workflow as separate infrastructure reviews.

## Distribution

Serve the UTF-8 JSON with an ETag and a short cache lifetime. A trusted local mirror can instead use sibling asset filenames. Recheck the reviewed digest before every install. Remove a compromised listing promptly and notify users. Removal alone cannot revoke installed content. Never commit tokens, signed query URLs or account data.
