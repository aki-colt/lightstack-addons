# LightStack Addons

[简体中文](README.zh-CN.md) · [Schema](schema.json) · [Examples](examples/index.json)

A metadata catalog for independent themes and Lua sources. The production [index](index.json) starts empty. The example IDs, filenames and hashes are test data. This repository carries no packages, artwork or accounts. The [Playnite submission model](https://github.com/JosefNemec/PlayniteAddonDatabase) inspired the separation of catalog and releases.

## Submit a change

1. Publish an independently versioned package, preview JPEG and icon in your own repository. Pin each URL to a full commit on raw.githubusercontent.com and record the lowercase SHA-256 of those exact bytes. Keep files at the repository root. Retain the previous version for recovery.
2. Open a pull request changing only the entry in `index.json`. Use a permanent reverse-domain ID. Include author, repository, changelog, capability and permission declarations. Increase the three-part version on every change. Compatibility uses inclusive lower and exclusive upper bounds for both LightStack and the extension API. Clients without the required capability must not install a package.
3. Reviewers verify namespace ownership, provenance, rights, hashes, sizes and behavior with disposable data. Inspect code and network grants separately for Lua. Source listings grant no execution or network permission. The initial client only installs reviewed data-only themes.
4. Run `python -m pip install jsonschema==4.25.1`, `python -B validate.py` and `python -B -m unittest`. CI checks declarations and the previous revision offline without fetching packages. Require independent approval before merging. Treat changes to this validator or workflow as separate infrastructure reviews.

## Distribution

Serve the UTF-8 JSON with an ETag and a short cache lifetime. A trusted local mirror can instead use sibling asset filenames. Recheck the reviewed digest before every install. Remove a compromised listing promptly and notify users. Removal alone cannot revoke installed content. Never commit tokens, signed query URLs or account data.
