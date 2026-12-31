# Awesome Exponential Platform [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of Exponential Platform repositories: the Platform distributions (Legacy, Nexus, DXP), the legacy bridge, Exponential Layouts for the Platform, Ibexa, eZ Platform and Netgen bundles and their forks, and the Symfony-side libraries they need.

Looking for Exponential (the kernel, its extensions, designs and site packages)? See [Awesome Exponential](https://github.com/se7enxweb/exponential-extensions-awesome-documentation).

Exponential Platform is the Symfony-based line of Exponential, maintained by 7x next to Exponential 6. This list is built from the public metadata of each repository by a script in this repository and rebuilt every week. Bundles are grouped by the Platform line their composer.json requires. Every entry shows its official status; open an entry to read its summary. A Platform bundle carries the GitHub topic [`exponential-platform-bundle`](https://github.com/topics/exponential-platform-bundle); an extension for the Exponential kernel carries `exponential-extension`.

## Contents

- [Status legend](#status-legend)
- [Distributions and kernels](#distributions-and-kernels)
- [Legacy bridge](#legacy-bridge)
- [Layouts and content browser](#layouts-and-content-browser)
- [Bundles by Platform line](#bundles-by-platform-line)
  - [Ibexa 5](#ibexa-5)
  - [Ibexa 4](#ibexa-4)
  - [Ibexa 3 and eZ Platform 3](#ibexa-3-and-ez-platform-3)
  - [eZ Platform 2](#ez-platform-2)
  - [eZ Platform 1](#ez-platform-1)
  - [Platform 5 (Symfony kernel 5.x)](#platform-5-symfony-kernel-5x)
- [Documentation](#documentation)
- [Tooling and development](#tooling-and-development)
- [Bundles without a stated line](#bundles-without-a-stated-line)
  - [Netgen bundles](#netgen-bundles)
  - [Ibexa and eZ Systems bundles](#ibexa-and-ez-systems-bundles)
  - [Community bundles](#community-bundles)
- [Symfony-side libraries](#symfony-side-libraries)
- [Whole list](#whole-list)

## Status legend

The status of each entry comes from the public metadata of its repository: the GitHub topics `supported`, `approved`, `community` or `deprecated` (or, for a repository whose 20 topics are taken, the `status_overrides` map in scripts/config.json), else `extra.exponential.status` in composer.json, else `<status>` in extension.xml. Official means the label 7x, CJW and the Exponential project give a package on their Official Status List. Installed by default means the composer.json of the kernel or of its PHP floor metapackage requires the package.

✅ Officially Supported · ☑️ Officially Approved · 🤝 Official Community Project · ⛔ Officially Deprecated · 📦 Installed by default · ⏳ Status pending (no public status label yet)

## Distributions and kernels

The Exponential Platform distributions (Legacy, Nexus, DXP) with their skeletons and starters, the CJW Nexus edition, and the Platform kernels and reference sites they are built from.

- [cjw-exponential-media-site-data](https://github.com/se7enxweb/cjw-exponential-media-site-data) - CJW Exponential Platform Nexus - JAC Example site installation data - Used By Exponential Platform Nexus and CJW Exponential Platform Nexus (Starter).

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/cjw-exponential-media-site-data` · PHP ^7.1.3 or ^8.0 · License: GPL-2.0-only · [Packagist](https://packagist.org/packages/se7enxweb/cjw-exponential-media-site-data)

  </details>

- [cjw-exponential-platform-nexus](https://github.com/se7enxweb/cjw-exponential-platform-nexus) - CMS is Platform Legacy + Media-Site + Layouts + PHP 8.6 + Composer vendor files included by default. Fork this distro of Exponential which supports a 7x Exponential Nexus v1.0.0.0.3 - Based Symfony 3.4 Kernel ...

  <details><summary>✅ Officially Supported</summary>

  "Please Note: This project is not associated with the original Exponential software or its original developer, eZ Systems or Ibexa".

  Exponential Platform has made it beyond it's end of life in 2022 and survived. Current releases are primarily aimed at easing the requirements to support current versions of the PHP language like PHP 8.3, 8.4, 8.5 and beyond php9

  7x is the North American corporation driving The Continued General Use, Support, Development, Hosting, Design of Exponential Platform Enterprise Open Source Content Management System in 2026.

  Composer: `se7enxweb/cjw-exponential-platform-nexus` · PHP ^7.1.3 or ^7.2 or ^7.4 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 or ^8.6 · License: GPL-2.0-or-later · PHP

  </details>

- [cjw-exponential-platform-nexus-starter](https://github.com/se7enxweb/cjw-exponential-platform-nexus-starter) - This CJW Exponential Platform Nexus Starter is a ready to run installation of Exponential Platform Nexus 1.0.0.6 (Fine tuned for SQLite Database Usage). Now Stable. Please Fork and Develop With This Software in Freedom!

  <details><summary>✅ Officially Supported</summary>

  "Please Note: This project is not associated with the original Exponential software or its original developer, eZ Systems or Ibexa".

  Exponential Platform has made it beyond it's end of life in 2022 and survived. Current releases are primarily aimed at easing the requirements to support current versions of the PHP language like PHP 8.3, 8.4, 8.5 and beyond php9

  7x is the North American corporation driving The Continued General Use, Support, Development, Hosting, Design of Exponential Platform Enterprise Open Source Content Management System in 2026.

  Composer: `se7enxweb/cjw-exponential-platform-nexus` · PHP ^8.3 or ^8.4 or ^8.5 or ^8.6 · License: GPL-2.0-or-later · PHP

  </details>

- [exponential-kernel](https://github.com/se7enxweb/exponential-kernel) - Kernel (Repository, MVC layer, REST) for Exponential Platform.

  <details><summary>🤝 Official Community Project</summary>

  No package metadata.

  </details>

- [exponential-platform](https://github.com/se7enxweb/exponential-platform) - 7x Exponential Platform 3.2.12 DXP / CMS based on the last free versions of eZ Platform v3.x. Symfony / New Stack Only.

  <details><summary>✅ Officially Supported</summary>

  This is an independent, 7x + community-driven continuation of the platform. The Exponential Platform codebase is stewarded and evolved by 7x (se7enx.com) and the open-source community of developers and integrators who have relied on it for decades.

  7x is the North American corporation driving the continued general use, support, development, hosting, and design of Exponential Platform Open Source Content Management System.

  Composer: `se7enxweb/exponential-platform` · PHP ~7.4 or ^8.0 · License: GPL-2.0-or-later · Shell · Fork of `ezsystems/ezplatform` · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform)

  </details>

- [exponential-platform-awesome-documentation](https://github.com/se7enxweb/exponential-platform-awesome-documentation) - Exponential Platform Awesome! A curated "Awesome" list of Exponential Platform repos, bundles for a Stable Internet + GNU/Linux/PHP/EXP/Platform.

  <details><summary>🤝 Official Community Project</summary>

  Looking for Exponential (the kernel, its extensions, designs and site packages)? See Awesome Exponential.

  Exponential Platform is the Symfony-based line of Exponential, maintained by 7x next to Exponential 6. This list is built from the public metadata of each repository by a script in this repository and rebuilt every week.

  Python

  </details>

- [exponential-platform-codeigniter-bridge](https://github.com/se7enxweb/exponential-platform-codeigniter-bridge) - CodeIgniter inside Exponential Platform: CodeIgniter 4 in-process through its own worker mode, reset after every request, or proxied with its own PHP-FPM pool.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for CodeIgniter: in-process needs CodeIgniter 4.7 (worker mode); proxied on 2.5, 3.3 and 4.6.

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-codeigniter-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-codeigniter-bridge)

  </details>

- [exponential-platform-custom-tags-bundle](https://github.com/se7enxweb/exponential-platform-custom-tags-bundle) - Exponential Platform custom tag library: ready-made rich text custom tags with typed attributes, nesting, aliases, translated labels and generated Online Editor configuration for DXP, Platform Legacy and Nexus v2 to ...

  <details><summary>⏳ Status pending</summary>

  Ready-made rich text custom tags for Exponential Platform (DXP, Legacy and Nexus): typed attributes, nesting rules, aliases, translated labels, an accessible Twig template per tag and the Online Editor configuration, all generated from one library.

  Composer: `se7enxweb/exponential-platform-custom-tags-bundle` · PHP ^8.4 · License: GPL-2.0-or-later · Twig · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-custom-tags-bundle)

  </details>

- [exponential-platform-drupal-bridge](https://github.com/se7enxweb/exponential-platform-drupal-bridge) - Drupal inside Exponential Platform: Drupal 11 and 12, in-process on DXP 5.x or proxied with its own PHP-FPM pool on every line from 2.5 to 6.x.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Drupal: Drupal 11 in-process on 5.x inside the session switch, otherwise proxied; Drupal 12 needs PHP 8.5 and is proxied.

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-drupal-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-drupal-bridge)

  </details>

- [exponential-platform-dxp](https://github.com/se7enxweb/exponential-platform-dxp) - 7x Exponential Platform DXP Meta Package (v6/v5/v4; Maintained by 7x; Provides Distinct Advanced Freedom Enabled Version of Ibexa DXP OSS) / See:.

  <details><summary>✅ Officially Supported</summary>

  se7enxweb/exponential-platform-dxp is the Composer metapackage of Exponential Platform DXP, the open source Digital Experience Platform maintained by 7x.

  Or start from the 2.x line of the ready-to-run starter, a built project that runs with PHP alone.

  Symfony Flex configures the project from the recipes in se7enxweb/sevenx-recipes. Add its endpoint to extra.symfony.endpoint in composer.json, as the skeleton does.

  The metapackage requires the 6.x line of every one of these packages directly, so each upstream name resolves to its se7enxweb package.

  Composer: `se7enxweb/exponential-platform-dxp` · PHP ^8.4 or ^8.5 or ^8.6 or ^8.7 · License: GPL-2.0-or-later · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-dxp)

  </details>

- [exponential-platform-dxp-php-floor](https://github.com/se7enxweb/exponential-platform-dxp-php-floor) - PHP-version floor metapackage for Exponential Platform DXP 4.6 skeletons (pulls patched graphql-php on PHP 7.4).

  <details><summary>✅ Officially Supported</summary>

  A Composer metapackage that lets the Exponential Platform DXP 4.6 projects (the DXP 4.6 skeletons and Exponential Platform Legacy 4.6) install on every PHP version they declare, from PHP 7.4 on, with Composer's security blocking on. It holds no code.

  A project requires "se7enxweb/exponential-platform-dxp-php-floor": "^1.0". Because the fork replaces webonyx/graphql-php at its own version, Packagist reports the upstream advisories against it: the project lists their ids under ...

  Composer: `se7enxweb/exponential-platform-dxp-php-floor` · PHP ≥ 8.0 · License: GPL-2.0-or-later

  </details>

- [exponential-platform-dxp-skeleton](https://github.com/se7enxweb/exponential-platform-dxp-skeleton) - 7x Exponential Platform DXP 3.0.0.x, 2.0.0.x (Skeleton; v6/v5; Maintained by 7x; Provides Platform 6.0.x/5.1.2) Ready right now for installation, general use and website / store / blog / app development projects -.

  <details><summary>✅ Officially Supported</summary>

  This is a website skeleton for Exponential Platform DXP v3.0 (Platform 6.0; Open Source). No LegacyBridge, no classic legacy kernel — the Symfony 8 new stack on 7x Synergy 8, running the Exponential Platform 6.0 OSS content engine.

  This is an independent, 7x + community-driven continuation of the platform. The Exponential Platform DXP codebase is stewarded and evolved by 7x (se7enx.com) and the open-source community of developers and integrators who have relied on it for decades.

  Composer: `se7enxweb/exponential-platform-dxp-skeleton` · PHP ^8.4.1 or ^8.5 or ^8.6 or ^8.7 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-dxp-skeleton)

  </details>

- [exponential-platform-dxp-starter](https://github.com/se7enxweb/exponential-platform-dxp-starter) - 7x : Exponential Platform DXP Starter Distribution - EPDSD - The ready to run installation (Fine tuned for SQLite Database Usage With Composer vendor directory requirements provided). Currently In Public Beta. Stable.

  <details><summary>✅ Officially Supported</summary>

  This repository is the ready-to-run starter of Exponential Platform DXP. It is a built copy of a project, not the skeleton itself: everything a fresh installation produces is committed, so a clone runs with PHP alone, without Composer, Yarn, Node.js or a ...

  Release 2.0.0.0 is built with composer create-project from se7enxweb/exponential-platform-dxp-skeleton 3.0.0.0 on se7enxweb/exponential-platform-dxp v6.0.0.1 (Exponential Platform DXP v3.0: the se7enxweb 6.0.0.x packages on 7x Synergy 8.2), installed on PHP ...

  PHP ^8.4.1 or ^8.5 or ^8.6 or ^8.7 · License: GPL-2.0-or-later · JavaScript

  </details>

- [exponential-platform-joomla-bridge](https://github.com/se7enxweb/exponential-platform-joomla-bridge) - Joomla 6 next to Exponential Platform on every line from DXP 2.5 to 6.x, proxied with its own PHP-FPM pool: SHA-256 verified release install, signed administrator sign-in plugin, CSRF conformance checks, Joomla CLI and ...

  <details><summary>⏳ Status pending</summary>

  Joomla 6 next to Exponential Platform on every line from DXP 2.5 to 6.x, proxied with its own PHP-FPM pool: SHA-256 verified release install, signed administrator sign-in plugin, CSRF conformance checks, Joomla CLI and scheduler through ...

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-joomla-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-joomla-bridge)

  </details>

- [exponential-platform-laravel-bridge](https://github.com/se7enxweb/exponential-platform-laravel-bridge) - Laravel inside Exponential Platform: Laravel 11 to 13 in-process on DXP 5.x and 6.x, proxied with its own PHP-FPM pool on every line.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Laravel: in-process where the laravel-shared-deps gate is on (5.x: Laravel 11 to 13, 6.x: Laravel 13), otherwise proxied.

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-laravel-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-laravel-bridge)

  </details>

- [exponential-platform-legacy](https://github.com/se7enxweb/exponential-platform-legacy) - 7x Exponential Platform Legacy (DXP/CMS) is a distribution of Exponential Platform v2 - v6 GPL Stable with Exponential (Legacy) Included (With SQLite support). Please fork our work! Project: Online Demo:.

  <details><summary>✅ Officially Supported</summary>

  Content written by either kernel is read by the other. Exponential Platform Layouts is installed by default, and 7x Synergy 8 provides Symfony 8. Supported PHP versions are 8.4 to 8.7.

  The 6.x branch is the 6.0 line. Its releases are tagged v6.0.0.x; ~6.0.0.0 installs the newest one.

  This repository holds every line of Exponential Platform Legacy. Each line is a branch; give the version when you create a project, so Composer takes the line you mean.

  Composer: `se7enxweb/exponential-platform-legacy` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `emodric/ezplatform-legacy` · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-legacy)

  </details>

- [exponential-platform-legacy-alpha1](https://github.com/se7enxweb/exponential-platform-legacy-alpha1) - Sources that include vendor dir in first draft at tracking changes required to boot this powerful simple Symfony based cms with PHP 8.2+ (Testing surrounds this version for initial compatiblity) all features tested as ...

  <details><summary>🤝 Official Community Project</summary>

  VCL

  </details>

- [exponential-platform-legacy-starter](https://github.com/se7enxweb/exponential-platform-legacy-starter) - 7x : Exponential Platform Legacy Starter Distribution - EPLSD - The ready to run installation of Exponential Platform v5 (Fine tuned for SQLite Database Usage With Composer vendor directory requirements provided).

  <details><summary>✅ Officially Supported</summary>

  This is the DXP v5 Starter Skeleton with full Legacy Bridge support by default — the recommended starting point for all new Exponential Platform Legacy v5 projects.

  This Starter Distribution is Powered By SQLite Database Default Configuration which works imeediatly in the browser upon installation.

  This is an independent, 7x + community-driven continuation of the platform. The Exponential Platform Legacy codebase is stewarded and evolved by 7x (se7enx.com) and the open-source community of developers and integrators who have relied on it for decades.

  Composer: `se7enxweb/exponential-platform-legacy` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP

  </details>

- [exponential-platform-multi-kernel-bundle](https://github.com/se7enxweb/exponential-platform-multi-kernel-bundle) - Run WordPress, Laravel, Drupal, Joomla, Plone and any PHP, Python or Ruby app inside one Exponential Platform project (DXP 2.5 to 6.x): in-process or proxied, one router with legacy fallback, signed single sign-on ...

  <details><summary>⏳ Status pending</summary>

  Run WordPress, Laravel, Drupal, Joomla, Plone and any PHP, Python or Ruby app inside one Exponential Platform project (DXP 2.5 to 6.x): in-process or proxied, one router with legacy fallback, signed single sign-on, cookie isolation, one cache purge for every ...

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Rollback: bin/console exponential:kernel:remove --yes (registration only). Stage A1 is a supported end state.

  Composer: `se7enxweb/exponential-platform-multi-kernel-bundle` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-bundle)

  </details>

- [exponential-platform-multi-kernel-profile-codeigniter](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-codeigniter) - Versioned CodeIgniter profile for the Exponential Platform Multi-Kernel bundle: supported CodeIgniter 4 releases, in-process and proxy transport, conformance probes and latency budgets, checked weekly against new ...

  <details><summary>⏳ Status pending</summary>

  Versioned CodeIgniter profile for the Exponential Platform Multi-Kernel bundle: supported CodeIgniter 4 releases, in-process and proxy transport, conformance probes and latency budgets, checked weekly against new upstream releases.

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for CodeIgniter: in-process needs CodeIgniter 4.7 (worker mode); proxied on 2.5, 3.3 and 4.6.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-codeigniter` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-codeigniter)

  </details>

- [exponential-platform-multi-kernel-profile-drupal](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-drupal) - Versioned Drupal profile for the Exponential Platform Multi-Kernel bundle: supported, deprecated and removed Drupal versions, transport, conformance probes and budgets, checked weekly against new upstream releases.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Drupal: Drupal 11 in-process on 5.x inside the session switch, otherwise proxied; Drupal 12 needs PHP 8.5 and is proxied.

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-drupal` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-drupal)

  </details>

- [exponential-platform-multi-kernel-profile-exponential](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-exponential) - Profile for Exponential installations as targets of the Exponential Platform Multi-Kernel bundle: run an Exponential 6 site or another platform line behind a newer platform, with signed identity, namespaced cache tags ...

  <details><summary>⏳ Status pending</summary>

  Profile for Exponential installations as targets of the Exponential Platform Multi-Kernel bundle: run an Exponential 6 site or another platform line behind a newer platform, with signed identity, namespaced cache tags, one purge and conformance checks, from ...

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for older Exponential or Exponential Platform: proxy only; set prefix_cookies: true on the instance (both sides use eZSESSID).

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-exponential` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-exponential)

  </details>

- [exponential-platform-multi-kernel-profile-generic](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-generic) - Generic profiles for the Exponential Platform Multi-Kernel bundle: bring any PHP app, Python WSGI or ASGI app, Ruby Rack app or Plone site behind Exponential Platform through its proxy path, with routing, signed ...

  <details><summary>⏳ Status pending</summary>

  Generic profiles for the Exponential Platform Multi-Kernel bundle: bring any PHP app, Python WSGI or ASGI app, Ruby Rack app or Plone site behind Exponential Platform through its proxy path, with routing, signed identity, cache tags and conformance checks.

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for generic HTTP, Python (WSGI, ASGI), Ruby (Rack) or Plone: proxy only.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-generic` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-generic)

  </details>

- [exponential-platform-multi-kernel-profile-joomla](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-joomla) - Versioned Joomla profile for the Exponential Platform Multi-Kernel bundle: supported Joomla releases, proxy transport, CSRF and conformance probes with latency budgets, checked weekly against new upstream releases.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Rollback: bin/console exponential:kernel:remove news --yes (registration only; files, tables and pool stay), then point DNS back (manual). Stage A1 is a supported end state.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-joomla` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-joomla)

  </details>

- [exponential-platform-multi-kernel-profile-laravel](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-laravel) - Versioned Laravel profile for the Exponential Platform Multi-Kernel bundle: supported Laravel versions, in-process and proxy transport, conformance probes and latency budgets, checked weekly against new upstream ...

  <details><summary>⏳ Status pending</summary>

  Versioned Laravel profile for the Exponential Platform Multi-Kernel bundle: supported Laravel versions, in-process and proxy transport, conformance probes and latency budgets, checked weekly against new upstream releases.

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Laravel: in-process where the laravel-shared-deps gate is on (5.x: Laravel 11 to 13, 6.x: Laravel 13), otherwise proxied.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-laravel` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-laravel)

  </details>

- [exponential-platform-multi-kernel-profile-symfony-app](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-symfony-app) - Versioned Symfony app profile for the Exponential Platform Multi-Kernel bundle: supported Symfony 6.4, 7 and 8 applications, in-process and proxy transport, conformance probes and latency budgets, checked weekly against ...

  <details><summary>⏳ Status pending</summary>

  Versioned Symfony app profile for the Exponential Platform Multi-Kernel bundle: supported Symfony 6.4, 7 and 8 applications, in-process and proxy transport, conformance probes and latency budgets, checked weekly against new upstream releases.

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Symfony app: in-process where the symfony-app-bundles gate is on (5.x: Symfony 7 apps, 6.x: Symfony 8 apps), otherwise proxied.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-symfony-app` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-symfony-app)

  </details>

- [exponential-platform-multi-kernel-profile-wordpress](https://github.com/se7enxweb/exponential-platform-multi-kernel-profile-wordpress) - Versioned WordPress profile for the Exponential Platform Multi-Kernel bundle: supported, deprecated and removed WordPress versions, transport, conformance probes and budgets, checked weekly against new upstream ...

  <details><summary>⏳ Status pending</summary>

  Versioned WordPress profile for the Exponential Platform Multi-Kernel bundle: supported, deprecated and removed WordPress versions, transport, conformance probes and budgets, checked weekly against new upstream releases.

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for WordPress: in-process on every line on MySQL/MariaDB; proxied on another database, for a second instance and under persistent workers.

  Composer: `se7enxweb/exponential-platform-multi-kernel-profile-wordpress` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-multi-kernel-profile-wordpress)

  </details>

- [exponential-platform-nexus](https://github.com/se7enxweb/exponential-platform-nexus) - 7x Exponential Platform Nexus (DXP/CMS): Platform v2-v6 + Exponential v6.x + Media Site + Exponential Platform Layouts + Synergy 8.2/7.4/5.4/3.4.

  <details><summary>✅ Officially Supported</summary>

  Content written by either kernel is read by the other. 7x Synergy 8 provides Symfony 8. Supported PHP versions are 8.4 to 8.7.

  The 6.x branch is the Nexus 6 line; its releases are tagged v6.0.0.x. Nexus 6 is the release number of this skeleton; Exponential Platform Layouts keeps its own numbering (2.0).

  Moving a site from one line to the next is described in chapter 11 of the book.

  Composer: `se7enxweb/exponential-platform-nexus` · PHP ≥ 8.4.1 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-nexus)

  </details>

- [exponential-platform-nexus-starter](https://github.com/se7enxweb/exponential-platform-nexus-starter) - 7x Exponential Platform Nexus Starter: ready-to-run Nexus 6.x with a SQLite demo included. Dual kernel: Platform 6 and Exponential 6 on one database, PHP 8.4-8.6. Fork this repository!

  <details><summary>✅ Officially Supported</summary>

  This repository is the ready-to-run starter of Exponential Platform Nexus: a built copy of a complete Exponential Platform Nexus installation.

  Use it to look at Exponential Platform Nexus, to demonstrate it, or as a known-good reference tree. To start a project you will develop further, install se7enxweb/exponential-platform-nexus itself with Composer (see "Developing a Project" below).

  The starter has one branch per major line of Exponential Platform Nexus. Pick the branch, or a release tag made from it, for the line you want to run.

  Composer: `se7enxweb/exponential-platform-nexus` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP

  </details>

- [exponential-platform-symfony-app-bridge](https://github.com/se7enxweb/exponential-platform-symfony-app-bridge) - Symfony applications inside Exponential Platform: Symfony 6.4, 7 and 8 apps in-process next to the platform (shared Symfony, own kernel and container) or proxied with their own PHP-FPM pool.

  <details><summary>⏳ Status pending</summary>

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for Symfony app: in-process where the symfony-app-bundles gate is on (5.x: Symfony 7 apps, 6.x: Symfony 8 apps), otherwise proxied.

  Before you start (manual): back up the site's files and database; note its address (PHP-FPM socket or HTTP address) and its document root.

  Composer: `se7enxweb/exponential-platform-symfony-app-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-symfony-app-bridge)

  </details>

- [exponential-platform-v4x-dxp-skeleton](https://github.com/se7enxweb/exponential-platform-v4x-dxp-skeleton) - 7x Exponential Platform v4.6.x DXP (Skeleton; v4; Maintained by 7x; Provides Ibexa DXP OSS v4.6.x) Ready for installation, general use and web development projects -.

  <details><summary>✅ Officially Supported</summary>

  This is a website skeleton for Exponential Platform DXP (Stable; Open Source).

  This is an independent, 7x + community-driven continuation of the platform. The Exponential Platform DXP codebase is stewarded and evolved by 7x (se7enx.com) and the open-source community of developers and integrators who have relied on it for decades.

  Maintained line: Exponential Platform DXP 4.6 (Platform v4 OSS) on 7x Synergy 5.4 (Symfony 5.4 LTS) with PHP 7.4 to 8.7 (tested to 8.6). The skeleton requires se7enxweb/synergy ~5.4.61, which replaces the symfony/ packages.

  Composer: `se7enxweb/exponential-platform-v4x-dxp-skeleton` · PHP ^7.4 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 or ^8.6 or ^8.7 · License: GPL-2.0-or-later · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-v4x-dxp-skeleton)

  </details>

- [exponential-platform-wordpress-bridge](https://github.com/se7enxweb/exponential-platform-wordpress-bridge) - WordPress inside Exponential Platform: in-process on every line from DXP 2.5 to 6.x, or proxied. WordPress 6 and 7, signed sign-in from the platform, shared menus and search, wp-cli through exponential:kernel:run, cron ...

  <details><summary>⏳ Status pending</summary>

  WordPress inside Exponential Platform: in-process on every line from DXP 2.5 to 6.x, or proxied. WordPress 6 and 7, signed sign-in from the platform, shared menus and search, wp-cli through exponential:kernel:run, cron through the platform, plugin installs ...

  Full guides: migrating an existing site and new site installation (all pages: kernel guide folder, doc.exponential.earth).

  Mode for WordPress: in-process on every line on MySQL/MariaDB; proxied on another database, for a second instance and under persistent workers.

  Composer: `se7enxweb/exponential-platform-wordpress-bridge` · PHP ^8.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-wordpress-bridge)

  </details>

- [ezplatform-ee](https://github.com/se7enxweb/ezplatform-ee) - Fork of the "ezplatform" meta repository, contains changes to composer.json that pull in all dependencies from updates.ez.no for Ibexa Experience (a commercial distribution of Ibexa Platform with additional features).

  <details><summary>☑️ Officially Approved</summary>

  The master branch of this repository is no longer in development. Please refer to ibexa/experience for the current, Flex-based repository.

  Ibexa Experience derives from Ibexa Platform. It is composed of a set of bundles. Ibexa Experience, like Ibexa Platform, is built on top of the Symfony framework (Full Stack). It has been in development since 2014.

  Composer: `ezsystems/ezplatform-ee` · PHP ^7.3 · License: proprietary · Shell · Fork of `ezsystems/ezplatform-ee`

  </details>

- [ezplatform-kernel](https://github.com/se7enxweb/ezplatform-kernel) - Exponential Platform Kernel (Repository, MVC layer, Symfony integration).

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-kernel` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-kernel`

  </details>

- [ezpublish-community](https://github.com/se7enxweb/ezpublish-community) - (OBSOLETE) Exponential (5.x), has been obsoleted by eZ Platform, the 6th/7th generation of eZ Publish. Corresponding repo can be found on.

  <details><summary>☑️ Officially Approved</summary>

  It strives to be database, platform and browser independent. Because it is browser based it can be used from anywhere, on any device, as long as you have access to the Internet.

  eZ Platform, formerly Exponential 6, uses the same Symfony kernel than Exponential 5, but does not include the legacy application, nor the dependent libraries. eZ Platform is where the new features are added.

  Composer: `ezsystems/ezpublish-community` · PHP ≥ 5.4.4 · License: GPL-2.0 · PHP · Fork of `ezsystems/ezpublish-community`

  </details>

- [ezpublish-community-sylius](https://github.com/se7enxweb/ezpublish-community-sylius) - Exponential 5 & Sylius E-Commerce integration.

  <details><summary>⛔ Officially Deprecated</summary>

  This repo is deprecated in favor of due to being based on now unsupported and pretty old versions of Exponential (2014.11) and Sylius (0.14). The new repo is based on current versions of both eZ Platform and Sylius.

  This repo provides an example integration of Exponential 5 and Sylius E-Commerce.

  Initial version of integration provides the ability to run Exponential and Sylius as one application, using the same database, but WITHOUT sharing users. Sharing users between Exponential and Sylius is planned for further releases.

  Composer: `netgen/ezpublish-community-sylius` · PHP ≥ 5.4.4 · License: GPL-2.0 · PHP · Fork of `netgen/ezpublish-community-sylius`

  </details>

- [ezpublish-kernel](https://github.com/se7enxweb/ezpublish-kernel) - Kernel (Repository, MVC layer, REST) for Exponential Platform.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezpublish-kernel` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezpublish-kernel`

  </details>

- [media-site](https://github.com/se7enxweb/media-site) - 7x Netgen Media Site (Powered by Exponential Platform Layouts & Exponential Platform).

  <details><summary>☑️ Officially Approved</summary>

  Netgen Media Site is a blueprint installation of Ibexa DXP used by Netgen to bootstrap new client projects. It integrates most of Netgen open source tools and bundles, including Netgen Layouts.

  This is a Symfony Flex website skeleton allowing installation of all editions of Ibexa DXP and Ibexa Open Source.

  For installation instructions of Ibexa DXP see either the official documentation or packages for specific editions: Ibexa Headless Ibexa Experience  Ibexa Commerce

  For installation instructions of Ibexa Open Source see ibexa/oss package.

  Composer: `se7enxweb/sevenx-netgen-media-site` · PHP ≥ 8.4 · License: (GPL-2.0-or-later or proprietary) · Twig · Fork of `netgen/media-site`

  </details>

- [media-site-data](https://github.com/se7enxweb/media-site-data) - Demo data for 7x Platform Media Site.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/media-site-data` · License: GPL-2.0-only · Fork of `netgen/media-site-data` · [Packagist](https://packagist.org/packages/se7enxweb/media-site-data)

  </details>

- [media-site-docs](https://github.com/se7enxweb/media-site-docs) - If any of the following steps fail, rerun the commands with sudo.

  <details><summary>☑️ Officially Approved</summary>

  This will build the documentation and place the generated HTML files in build/html directory.

  HTML · Fork of `netgen/media-site-docs`

  </details>

- [media-site-legacy](https://github.com/se7enxweb/media-site-legacy) - 7x Netgen Media Site Legacy - A variant of Netgen Media Site with Ibexa v4 OSS and Exponential Legacy (Powered by Exponential Platform Layouts).

  <details><summary>☑️ Officially Approved</summary>

  Netgen Media Site is a blueprint installation of Ibexa DXP used by Netgen to bootstrap new client projects. It integrates most of Netgen open source tools and bundles, including Netgen Layouts.

  This is a Symfony Flex website skeleton allowing installation of all editions of Ibexa DXP and Ibexa Open Source.

  For installation instructions of Ibexa DXP see either the official documentation or packages for specific editions: Ibexa Headless Ibexa Experience  Ibexa Commerce

  For installation instructions of Ibexa Open Source see ibexa/oss package.

  Composer: `se7enxweb/media-site-legacy` · PHP ≥ 8.2 · License: (GPL-2.0-or-later or proprietary) · Twig · Fork of `netgen/media-site-legacy`

  </details>

- [media-site-legacy-data](https://github.com/se7enxweb/media-site-legacy-data) - Demo data for Netgen Media Site with Ibexa and Exponential.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/media-site-legacy-data` · License: GPL-2.0-only · Fork of `netgen/media-site-legacy-data`

  </details>

- [netgen-ezpublish-kernel](https://github.com/se7enxweb/netgen-ezpublish-kernel) - Exponential API and kernel. This is the heart of Exponential 5. This is a v2014.11 kernel, maintained for bugfixes by Netgen.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/ezpublish-kernel` · PHP ≥ 5.4.4 · License: GPL-2.0 · PHP · Fork of `netgen/ezpublish-kernel`

  </details>

- [NetgenDemoSiteApp](https://github.com/se7enxweb/NetgenDemoSiteApp) - Netgen Demo Site App is a prototype application built with React Native (v0.33) that fetches content from Exponential REST API.

  <details><summary>☑️ Officially Approved</summary>

  Netgen Demo Site App is a prototype application built with React Native (v0.33) that fetches content from Exponential REST API. Application was built for experimental purposes in order to test feasibility of making cross-platform mobile applications atop of ...

  These instructions will get you a copy of the project up and running on your local machine for development purposes. Instructions will cover dependencies for both Android and iOS platform.

  JavaScript · Fork of `netgen/NetgenDemoSiteApp`

  </details>

- [oss-skeleton](https://github.com/se7enxweb/oss-skeleton) - Repository of the oss-skeleton project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `ibexa/oss-skeleton` · License: (GPL-2.0-only or proprietary) · Fork of `ibexa/oss-skeleton`

  </details>

- [prime](https://github.com/se7enxweb/prime) - 7x Prime v2.9.0.x - The official continuation of the original Symfony v2.x Framework maintained by 7x. For general use for end user website development with PHP 8.x.

  <details><summary>✅ Officially Supported</summary>

  The Symfony 2.8.52 codebase was the final upstream release of the Symfony 2.x line. Thousands of production applications built on this component library remained in active use because the architecture — a composable component system, powerful routing, full DI ...

  7x Prime (v2.9) is the first release branch that brings this codebase fully into the PHP 8.x era.

  7x is a North American web software corporation with over 24 years of experience building and maintaining PHP web applications and content platforms.

  Composer: `se7enxweb/prime` · PHP ^7.4 or ^8.0 · License: MIT · PHP · [Packagist](https://packagist.org/packages/se7enxweb/prime)

  </details>

- [website-skeleton](https://github.com/se7enxweb/website-skeleton) - This is a Symfony Flex website skeleton allowing installation of all editions of Ibexa DXP and Ibexa Open Source.

  <details><summary>☑️ Officially Approved</summary>

  For installation instructions of Ibexa DXP see either the official documentation or packages for specific editions: Ibexa Headless Ibexa Experience  Ibexa Commerce

  For installation instructions of Ibexa Open Source see ibexa/oss package.

  Composer: `ibexa/website-skeleton` · PHP ≥ 8.3 · License: (GPL-2.0-only or proprietary) · Fork of `ibexa/website-skeleton`

  </details>

## Legacy bridge

The bridge that runs the Exponential legacy kernel inside a Platform installation, and the bundles that build on it: legacy-aware site bundles, settings and workflow bridges.

- [crevillo-ezplatform-legacy](https://github.com/se7enxweb/crevillo-ezplatform-legacy) - Install eZ Platfrom and Exponential in one go.

  <details><summary>☑️ Officially Approved</summary>

  eZ Platform with Legacy will just do this for you, allowing the installation of eZ Platform and old legacy code without the need to manually modify anything.

  TL;DR: supported PHP versions are 5.5, 5.6 and 7.0 (for dev use), using mod_php or php-fpm, and either MySQL 5.5/5.6 or MariaDB 5.5/10.0.

  Composer: `crevillo/ezplatform-legacy` · PHP ~5.5 or ~7.0 · License: GPL-2.0 · Shell · Fork of `crevillo/ezplatform-legacy`

  </details>

- [ezlegacy-tools-bundle](https://github.com/se7enxweb/ezlegacy-tools-bundle) - Exponential Tools bundle.

  <details><summary>🤝 Official Community Project</summary>

  Configuration / Type / Description / -------------------------/------------------/---------------------------------------------------------------------------------------------------/ legacy-settings-install / array of strings / ...

  public function registerBundles() { $bundles = array( // ... new Novactive\EzLegacyToolsBundle\NovactiveEzLegacyToolsBundle(), ); }

  Composer: `novactive/ezlegacy-tools-bundle` · License: MIT · PHP · Fork of `Novactive/ezlegacy-tools-bundle`

  </details>

- [ForlagshusetLegacyIniBundle](https://github.com/se7enxweb/ForlagshusetLegacyIniBundle) - Replace Exponential INI settings files with yaml configuration files.

  <details><summary>🤝 Official Community Project</summary>

  This bundle is based on legacy settings injection mechanism  INI settings can be injected per siteaccess group.

  Create app/config/legacy.yml file and put forlagshuset_legacy_ini configuration inside (example for Netgen Admin UI below).

  Add - { resource: legacy.yml } to imports section in ezplatform.yml

  This Bundle was created in 2017 by Ivan Herak  and Igor Makowski 

  Composer: `forlagshuset/legacy-ini-bundle` · License: MIT · PHP · Fork of `brookinsconsulting/ForlagshusetLegacyIniBundle`

  </details>

- [ibexa-legacy-bridge](https://github.com/se7enxweb/ibexa-legacy-bridge) - Formerly LegacyBundle, this was moved out and can be used as a optional bridge between Ibexa OSS and Exponential to simplify migration to Ibexa OSS.

  <details><summary>✅ Officially Supported</summary>

  This package integrates Exponential into eZ Platform. It is an enhanced version of LegacyBundle that were part of Exponential 5.x, providing even more features to simplify running Platform stack and legacy together.

  It is meant to be installed as an addition to eZ Platform 1.13.x - 2.x installs when you need legacy for migration.

  NOTE: Legacy bridge will not be supported on eZ Platform 3.x eZ Platform 3.x aims to finally start improving database schema again, which will break legacy comparability.

  Composer: `se7enxweb/ibexa-legacy-bridge` · License: GPL-2.0-or-later · PHP · Fork of `netgen/ibexa-legacy-bridge` · [Packagist](https://packagist.org/packages/se7enxweb/ibexa-legacy-bridge)

  </details>

- [IbexaLegacyWorkflow](https://github.com/se7enxweb/IbexaLegacyWorkflow) - Port of the Exponential Workflow framework to Ibexa.

  <details><summary>🤝 Official Community Project</summary>

  Ports Exponential kernel/workflow and kernel/trigger to Ibexa DXP 4.x using public Repository APIs only — no edits under vendor/ibexa, no legacy ezworkflow tables.

  Author: Thiago Campos Viana — @haeretici on X · YouTube: tcviana

  The legacy/ directory is read-only reference (original kernel + workflow.ini). See SUPPORTED.md for the full scope map.

  Example: content_publish → before runs pre_publish, after runs post_publish. The matrix lists every operation in ibexa_legacy_workflow.available_operations.

  PHP · Fork of `haeretici/IbexaLegacyWorkflow`

  </details>

- [legacy-cli](https://github.com/se7enxweb/legacy-cli) - This is the legacy version of Platform.sh's command-line interface. The new version is at:.

  <details><summary>☑️ Officially Approved</summary>

  The Legacy Platform.sh CLI is the legacy version of the command-line interface for Platform.sh. For the current Platform.sh CLI, check this repository.

  For manual installation, you can also download the latest binaries.

  This installation method is considered legacy and is discouraged, use one of the methods above instead. Starting with version 5.x, this installation method will not be supported.

  Composer: `platformsh/cli` · PHP ≥ 5.5.9 · License: MIT · PHP · Fork of `platformsh/legacy-cli`

  </details>

- [LegacyBridge](https://github.com/se7enxweb/LegacyBridge) - Exponential LegacyBridge bundle is used as a optional bridge between Exponential Platform and Exponential Platform Legacy to simplify migration to Exponential Platform DXP / Nexus.

  <details><summary>✅ Officially Supported</summary>

  LegacyBridge runs the Exponential legacy kernel inside the Symfony-based Exponential Platform. One installation serves both: the Platform's Symfony routes and controllers, and every legacy module, template, design and extension, on one database with one login.

  This is the 6.x branch. It is the bridge for Exponential Platform Legacy 6.

  LegacyBridge was originally developed by eZ Systems as eZ Platform Legacy Bridge, an extract of the legacy compatibility layer of Exponential 5. 7x (se7enx.com) maintains this fork and its newer lines.

  Composer: `se7enxweb/legacy-bridge` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/LegacyBridge` · [Packagist](https://packagist.org/packages/se7enxweb/legacy-bridge)

  </details>

- [platform-legacy-installer-bundle](https://github.com/se7enxweb/platform-legacy-installer-bundle) - Repository of the platform-legacy-installer-bundle project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `crevillo/ezplatform-legacy-installer-bundle` · License: GPL-2.0 · PHP · Fork of `crevillo/platform-legacy-installer-bundle`

  </details>

- [site-legacy-bundle](https://github.com/se7enxweb/site-legacy-bundle) - 7x Site Legacy Bundle is an Exponential Platform bundle that implements common features that are used by 7x to implement platform/synergy/symfony websites. This bundle acts as a glue between new and legacy kernels.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Site Legacy Bundle is an Ibexa OSS bundle that implements common features that are used by Netgen to implement websites. This bundle acts as a glue between new and legacy kernels.

  This package is not intended to be used standalone, but is instead designed to be used as a base bundle for Netgen sites based on Ibexa OSS with Legacy Bridge, like Netgen Media Site.

  Composer: `se7enxweb/site-legacy-bundle` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `netgen/site-legacy-bundle` · [Packagist](https://packagist.org/packages/se7enxweb/site-legacy-bundle)

  </details>

## Layouts and content browser

Netgen Layouts for the Platform: the layout engine, its UI, the content browser, the Platform adapters and query handlers, and the 7x tools around them.

- [content-browser](https://github.com/se7enxweb/content-browser) - Netgen Content Browser is a Symfony bundle that provides an interface which selects items from any kind of backend and returns the IDs of selected items back to the calling code.

  <details><summary>🤝 Official Community Project</summary>

  Running tests requires that you have complete vendors installed, so run composer install before running the tests.

  Composer: `se7enxweb/content-browser` · PHP ^7.4 or ^8.0 · License: MIT · PHP · Fork of `netgen-layouts/content-browser` · [Packagist](https://packagist.org/packages/se7enxweb/content-browser)

  </details>

- [content-browser-docs](https://github.com/se7enxweb/content-browser-docs) - Developer docs for Netgen Content Browser.

  <details><summary>☑️ Officially Approved</summary>

  If any of the following steps fail, rerun the commands with sudo.

  This will build the documentation and place the generated HTML files in build/html directory.

  HTML · Fork of `netgen-layouts/content-browser-docs`

  </details>

- [content-browser-ezplatform](https://github.com/se7enxweb/content-browser-ezplatform) - Netgen Content Browser & eZ Platform integration.

  <details><summary>🤝 Official Community Project</summary>

  Running tests requires that you have complete vendors installed, so run composer install before running the tests.

  Composer: `se7enxweb/content-browser-ezplatform` · License: GPL-2.0-or-later · PHP · Fork of `netgen-layouts/content-browser-ezplatform` · [Packagist](https://packagist.org/packages/se7enxweb/content-browser-ezplatform)

  </details>

- [content-browser-ibexa](https://github.com/se7enxweb/content-browser-ibexa) - 7x Exponential Platform Content Browser integration.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/content-browser-ibexa` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/content-browser-ibexa`

  </details>

- [layouts-coding-standard](https://github.com/se7enxweb/layouts-coding-standard) - Coding standard for Exponential Platform Layouts.

  <details><summary>☑️ Officially Approved</summary>

  This repository provides a default configuration used by all Netgen Layouts projects to check for coding standards violations. The config is based on PHP CS Fixer.

  Composer: `netgen/layouts-coding-standard` · PHP ^8.4 · License: MIT · PHP · Fork of `netgen-layouts/layouts-coding-standard`

  </details>

- [layouts-core](https://github.com/se7enxweb/layouts-core) - Exponential Platform Layouts enables you to build and manage complex web pages in a simpler way and with less coding. This is the core of Layouts, its heart and soul! More at.

  <details><summary>🤝 Official Community Project</summary>

  This repository is the core/kernel of Exponential Platform Layouts. It is not to be installed as a standalone package. Instead, read the installation instructions on how to install the complete Exponential Platform Layouts to your Symfony based app.

  On a site which shares its database with Exponential, the layouts, blocks, collections and mappings made in Exponential Layouts are read directly from its own tables (explayouts).

  Composer: `se7enxweb/layouts-core` · PHP ^8.4 · License: MIT · PHP · Fork of `netgen-layouts/layouts-core` · [Packagist](https://packagist.org/packages/se7enxweb/layouts-core)

  </details>

- [layouts-docs](https://github.com/se7enxweb/layouts-docs) - Developer docs for Exponential Platform Layouts.

  <details><summary>☑️ Officially Approved</summary>

  If any of the following steps fail, rerun the commands with sudo.

  This will build the documentation and place the generated HTML files in build/html directory.

  BitBake · Fork of `netgen-layouts/layouts-docs`

  </details>

- [layouts-ezplatform](https://github.com/se7enxweb/layouts-ezplatform) - Exponential Platform Layouts & Exponential / eZ Platform integration.

  <details><summary>🤝 Official Community Project</summary>

  Running tests requires that you have complete vendors installed, so run composer install before running the tests.

  You can run unit tests by simply calling vendor/bin/phpunit from the repo root. This will use an in memory SQLite database.

  where MySQL://root@localhost/nglayouts is a DSN to your MySQL database.

  Composer: `se7enxweb/layouts-ezplatform` · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-ezplatform`

  </details>

- [layouts-ezplatform-relation-list-query](https://github.com/se7enxweb/layouts-ezplatform-relation-list-query) - This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via relation list field type available in any content in eZ Platform CMS.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides Netgen Layouts query that makes it possible to add items to block via relation list field type available in any content in eZ Platform CMS.

  Due to how prepending configuration of other bundles works in Symfony, to make this query type display after the existing eZ Platform query type, you need to add the bundle BEFORE NetgenLayoutsEzPlaformBundle in the list of activated bundles.

  Composer: `se7enxweb/layouts-ezplatform-relation-list-query` · License: GPL-2.0-or-later · PHP · Fork of `netgen-layouts/layouts-ezplatform-relation-list-query`

  </details>

- [layouts-ezplatform-site-api](https://github.com/se7enxweb/layouts-ezplatform-site-api) - Exponential Platform Layouts & eZ Platform Site API integration.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/layouts-ezplatform-site-api` · License: GPL-2.0-or-later · PHP · Fork of `netgen-layouts/layouts-ezplatform-site-api` · [Packagist](https://packagist.org/packages/se7enxweb/layouts-ezplatform-site-api)

  </details>

- [layouts-ezplatform-tags-query](https://github.com/se7enxweb/layouts-ezplatform-tags-query) - This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via Tags field type available in any content in eZ Platform CMS.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides Netgen Layouts query that makes it possible to add items to block via Tags field type available in any content in eZ Platform CMS.

  Due to how prepending configuration of other bundles works in Symfony, to make this query type display after the existing eZ Platform query type, you need to add the bundle BEFORE NetgenLayoutsEzPlatformBundle in the list of activated bundles.

  Composer: `se7enxweb/layouts-ezplatform-tags-query` · License: GPL-2.0-or-later · PHP · Fork of `netgen-layouts/layouts-ezplatform-tags-query`

  </details>

- [layouts-ibexa](https://github.com/se7enxweb/layouts-ibexa) - Exponential Platform Layouts & Exponential Platform DXP integration.

  <details><summary>🤝 Official Community Project</summary>

  Symfony Flex will automatically enable the bundle and import the routes.

  If the content of the site is in MongoDB, Exponential Platform Layouts keeps its layouts there too. Nothing has to be configured: the address of the database decides.

  On MongoDB there are only the layouts of Exponential Layouts. The layouts, blocks, lists and mappings are in the collections explayouts, which Exponential Layouts uses as well.

  A site which needs one of these has to keep its database in SQL. Layouts in the tables nglayouts of an SQL database are not moved to MongoDB.

  Composer: `se7enxweb/layouts-ibexa` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-ibexa`

  </details>

- [layouts-ibexa-relation-list-query](https://github.com/se7enxweb/layouts-ibexa-relation-list-query) - This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via relation list field type available in any content in Ibexa Platform CMS.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via relation list field type available in any content in Ibexa CMS CMS.

  Due to how prepending configuration of other bundles works in Symfony, to make this query type display after the existing Ibexa CMS query type, you need to add the bundle BEFORE NetgenLayoutsIbexaBundle in the list of activated bundles.

  Composer: `se7enxweb/layouts-ibexa-relation-list-query` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-ibexa-relation-list-query`

  </details>

- [layouts-ibexa-site-api](https://github.com/se7enxweb/layouts-ibexa-site-api) - Exponential Platform Layouts & Ibexa Site API integration.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/layouts-ibexa-site-api` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-ibexa-site-api`

  </details>

- [layouts-ibexa-tags-query](https://github.com/se7enxweb/layouts-ibexa-tags-query) - This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via Tags field type available in any content in Ibexa Platform CMS.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides Exponential Platform Layouts query that makes it possible to add items to block via Tags field type available in any content in Ibexa CMS CMS.

  Due to how prepending configuration of other bundles works in Symfony, to make this query type display after the existing Ibexa CMS query type, you need to add the bundle BEFORE NetgenLayoutsIbexaBundle in the list of activated bundles.

  Composer: `se7enxweb/layouts-ibexa-tags-query` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-ibexa-tags-query`

  </details>

- [layouts-remote-media](https://github.com/se7enxweb/layouts-remote-media) - Exponential Platform Layouts & Remote Media integration.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/layouts-remote-media` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen-layouts/layouts-remote-media` · [Packagist](https://packagist.org/packages/se7enxweb/layouts-remote-media)

  </details>

- [layouts-routing](https://github.com/se7enxweb/layouts-routing) - Repository of the layouts-routing project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/layouts-routing` · PHP · Fork of `netgen/layouts-routing`

  </details>

- [layouts-standard](https://github.com/se7enxweb/layouts-standard) - Exponential Platform Layouts enables you to build and manage complex web pages in a simpler way and with less coding. This package provides a set of most used blocks and layouts for building content rich web sites.

  <details><summary>🤝 Official Community Project</summary>

  This package provides a set of most used blocks and layouts for Exponential Platform Layouts for building rich content websites. It is a starting point when installing Exponential Platform Layouts.

  Read the installation instructions on how to install the complete Exponential Platform Layouts to your Symfony based app.

  These are kept up to date as new versions of 3rd party products are released.

  Composer: `netgen/layouts-standard` · PHP ^8.4 · License: MIT · PHP · Fork of `netgen-layouts/layouts-standard`

  </details>

- [layouts-symfony-site](https://github.com/se7enxweb/layouts-symfony-site) - Skeleton project allowing you to bootstrap a new site based on Exponential Platform Layouts and Symfony.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/layouts-symfony-site` · PHP ≥ 8.4 · License: MIT · PHP · Fork of `netgen-layouts/layouts-symfony-site`

  </details>

- [layouts-ui](https://github.com/se7enxweb/layouts-ui) - Exponential Platform Layouts user interface.

  <details><summary>🤝 Official Community Project</summary>

  This repository contains the user interface for Exponential Platform Layouts.

  Before building the project for the first time, you need to fill some configuration used by BrowserSync, namely domain and path under which the project will be available.

  Copy grunt.json.dist file to grunt.json and change domain and start_path to correct values. Usually, you will need to update only the domain, since the path is preconfigured with a correct value.

  Composer: `netgen/layouts-ui` · PHP ^8.4 · License: MIT · JavaScript · Fork of `netgen-layouts/layouts-ui`

  </details>

- [layouts-ui-components](https://github.com/se7enxweb/layouts-ui-components) - A set of Lit based web components for driving frontend editing features.

  <details><summary>☑️ Officially Approved</summary>

  This sample modern-web.dev's @web/test-runner along with Mocha, Chai, and some related helpers for testing. See the modern-web.dev testing documentation for more information.

  Alternatively the test:prod and test:prod:watch commands will run your tests in Lit's production mode.

  This sample uses modern-web.dev's @web/dev-server for previewing the project without additional build steps. Web Dev Server handles resolving Node-style "bare" import specifiers, which aren't supported in browsers.

  JavaScript · Fork of `netgen-layouts/layouts-ui-components`

  </details>

- [query-translator](https://github.com/se7enxweb/query-translator) - A search query translator with AST representation.

  <details><summary>✅ Officially Supported</summary>

  Query Translator takes a search string as user input and converts it into something a search backend can understand. Technically, it's a search query translator with abstract syntax tree representation.

  word "phrase" (group) +mandatory -prohibited AND && OR // NOT ! #tag @user domain:term

  User input means you have to expect errors and handle them gracefully. Because of that, the parser is completely resistant to errors. Syntax tree will contain detailed information about corrections applied to make sense of the user input.

  Composer: `se7enxweb/query-translator` · PHP ^7.0 or ^8.0 · License: MIT · PHP · Fork of `netgen/query-translator`

  </details>

- [query-translator-demo](https://github.com/se7enxweb/query-translator-demo) - Demo project for the Query Translator library.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/query-translator-demo` · License: MIT · PHP · Fork of `netgen/query-translator-demo`

  </details>

- [SevenxExpPlatformNGSubtreeCopyWithLayouts](https://github.com/se7enxweb/SevenxExpPlatformNGSubtreeCopyWithLayouts) - Exponential Platform Nexus v5 / Ibexa DXP OSS + NG Layouts - Copy Subtree and Retain Section, Object State, NG Layout Assignment Meta Datas. Great for active developers!

  <details><summary>🤝 Official Community Project</summary>

  Ibexa's built-in LocationService::copySubtree() creates new locations with new IDs but loses three pieces of metadata that are not part of content versions: the Netgen Layouts resolver rules, the section assignment, and the object state assignments.

  The project's existing composer.json autoload entry "App\\": "src/" covers this namespace automatically — no additional PSR-4 entry is needed and none was added adding a second overlapping entry triggers Symfony's DebugClassLoader to double-include the ...

  Composer: `se7enxweb/exp-platform-ng-subtree-copy-with-layouts` · PHP ≥ 8.2 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-platform-ng-subtree-copy-with-layouts)

  </details>

## Bundles by Platform line

Bundles whose composer.json requires a specific Platform line: Ibexa (ibexa/*), eZ Platform (ezsystems/ezplatform-kernel, ezsystems/ezpublish-kernel). The newest line a bundle supports decides its section.

### Ibexa 5

Bundles that require Ibexa 5 packages (ibexa/* 5.x).

- [automated-translation](https://github.com/se7enxweb/automated-translation) - Repository of the automated-translation project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `ibexa/automated-translation` · PHP ^8.3 · License: (GPL-2.0-only or proprietary) · PHP · Fork of `ibexa/automated-translation`

  </details>

- [exp-richtext-field-toolbar-bundle](https://github.com/se7enxweb/exp-richtext-field-toolbar-bundle) - Per-field RichText toolbars and allowed formats for Exponential Platform, enforced in the editor and on save.

  <details><summary>✅ Officially Supported</summary>

  Give every RichText field its own editor. A short "summary" field can offer bold, italic and link only, while the "body" field of the same content type keeps headings and lists, and neither of them takes tables or embeds.

  Register Se7enxweb\ExpRichTextFieldToolbarBundle\ExpRichTextFieldToolbarBundle::class =&gt; ('all' =&gt; true) in config/bundles.php (Flex does it), then run bin/console assets:install public --symlink --relative and bin/console cache:clear. Details: doc/INSTALL.md.

  All formats, enforcement modes and an API example: doc/USAGE.md.

  Composer: `se7enxweb/exp-richtext-field-toolbar-bundle` · PHP ≥ 8.3 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-richtext-field-toolbar-bundle)

  </details>

- [exp-solr-index-extras-bundle](https://github.com/se7enxweb/exp-solr-index-extras-bundle) - Extra Solr index fields for Exponential Platform (ancestor, relation names, exact title, publish year/month) with criteria, sort clauses and an exact-title boost.

  <details><summary>✅ Officially Supported</summary>

  The exact-title boost puts an item whose title is the search text above items that only mention the words more often: a search for "mountain bike" lists "Mountain Bike" first, not "Mountain Bike Maintenance Guide for Mountain Bike Owners".

  The search engine must be Solr (SEARCH_ENGINE=Solr); no Solr schema change is needed, the fields use the engine's dynamic field suffixes.

  Or the ready query type: ExpSolrIndexExtras:ExactFirstSearch with the parameters text, boost, content_types, subtree, limit, offset.

  Composer: `se7enxweb/exp-solr-index-extras-bundle` · PHP ≥ 8.3 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-solr-index-extras-bundle)

  </details>

- [eztoolbox](https://github.com/se7enxweb/eztoolbox) - Bundle used in SQLI projects gathering some bundles like "SQLI Entities Manager", "SQLI ContentType Installer", "SQLI Command Toolbox", some helpers and some Twig operators.

  <details><summary>🤝 Official Community Project</summary>

  SQLI eZToolbox is a bundle used in SQLI projects gathering some bundles like "SQLI Entities Manager", "SQLI Command Toolbox", some helpers and some Twig operators Compatible with eZPlatform/Ibexa &gt;= 2.x.

  eZToolbox follow the same major release number as Ibexa (eZPlatform for older versions), so please adapt the composer require command to match with your version of Ibexa.

  Activate the bundle in config/bundles.php AFTER all eZSystem/Ibexa bundles

  Composer: `sqli/eztoolbox` · PHP ≥ 8.3 · License: MIT · PHP · Fork of `sqli/eztoolbox`

  </details>

- [metadata-bundle](https://github.com/se7enxweb/metadata-bundle) - 7x Exponential Platform Metadata bundle for Exponential / eZ Platform. Based on xrowmetadata extension for Exponential / Exponential Legacy.

  <details><summary>🤝 Official Community Project</summary>

  Metadata bundle for Ibexa OSS, implementing a field type for metadata manipulation.

  It is based on and is compatible with xrowmetadata extension for Exponential and its data type.

  Composer: `se7enxweb/metadata-bundle` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/metadata-bundle` · [Packagist](https://packagist.org/packages/se7enxweb/metadata-bundle)

  </details>

- [oss](https://github.com/se7enxweb/oss) - 7x Exponential Platform OSS (Pure). See our sources at: se7enxweb/exponential-platform-dxp.

  <details><summary>✅ Officially Supported</summary>

  This is a metapackage for Symfony Flex-based Ibexa Open Source installation.

  Composer: `se7enxweb/oss` · PHP ≥ 8.3 · License: GPL-2.0-or-later · Fork of `ibexa/oss` · [Packagist](https://packagist.org/packages/se7enxweb/oss)

  </details>

- [templated-uri-bundle](https://github.com/se7enxweb/templated-uri-bundle) - Fork of hautelook/templated-uri-bundle. Symfony Bundle for the library. hautelook/TemplatedUriRouter provides a RFC-6570 compatible Symfony router and URL Generator.

  <details><summary>✅ Officially Supported</summary>

  If you are using Symfony Flex, this bundle is added automatically to your bundles.php file.

  Composer: `se7enxweb/templated-uri-bundle` · PHP ≥ 8.3 · License: MIT · PHP · Fork of `ibexa/templated-uri-bundle`

  </details>

### Ibexa 4

Bundles that require Ibexa 4 packages (ibexa/* 4.x), the line of Exponential Platform DXP 4.6.

- [AlmaviaCXIbexaTranslationUiBundle](https://github.com/se7enxweb/AlmaviaCXIbexaTranslationUiBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  This bundle integrate the UI provided by into the Ibexa Admin UI.

  Add the lib to your composer.json, run composer require almaviacx/ibexatranslationuibundle to refresh dependencies.

  Then inject the bundle in the config\bundles.php of your application.

  Composer: `almaviacx/ibexatranslationuibundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/AlmaviaCXIbexaTranslationUiBundle`

  </details>

- [better-ibexa-admin-ui](https://github.com/se7enxweb/better-ibexa-admin-ui) - Implements an enhanced administration UI for Ibexa DXP.

  <details><summary>🤝 Official Community Project</summary>

  Better Ibexa Admin UI implements an enhanced administration UI for Ibexa DXP that adds some missing features we loved from Exponential administration interface.

  Composer: `netgen/better-ibexa-admin-ui` · License: GPL-2.0-only · PHP · Fork of `netgen/better-ibexa-admin-ui`

  </details>

- [example-3rd-party-extension](https://github.com/se7enxweb/example-3rd-party-extension) - This package contains the currency-exchange-rate functionality for Ibexa DXP.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `acme/currency-exchange-rate` · PHP ^7.4 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ibexa/example-3rd-party-extension`

  </details>

- [ezdataflow-bundle](https://github.com/se7enxweb/ezdataflow-bundle) - Import/export bundle for eZ Platform / Ibexa Content based on Code-Rhapsodie Dataflow.

  <details><summary>🤝 Official Community Project</summary>

  Ibexa DataflowBundle is a bundle integrating Code Rhapsodie Dataflow bundle into Ibexa 4.0+. Dataflows can be piloted from an interface integrated into the Ibexa backoffice.

  The UI lets you create workflow processes from any defined DataflowTypes, and set options to each.

  Please refer to the Code-Rhapsodie Dataflow Bundle installation guide.

  Please refer to the Code-Rhapsodie Dataflow Bundle Queue section.

  Composer: `code-rhapsodie/ezdataflow-bundle` · PHP ^7.4 or ^8.0 · License: MIT · PHP · Fork of `code-rhapsodie/ezdataflow-bundle`

  </details>

- [ezplatform-activities-log](https://github.com/se7enxweb/ezplatform-activities-log) - UI Interface for several system activities and user history for eZ Platform 3+.

  <details><summary>🤝 Official Community Project</summary>

  This bundle allows you to log user and system events from the UI or using API. See screenshots.

  It is a lightweight implementation compared to EdgarEzUIAuditBundle (!only for eZ Platform /Ibexa 2.x) which provide more details.

  Other Events will be added gradually : Any contribution is welcome

  Note: use doc/mysql.sql to create the DB activities_log table if you got some doctrine issues

  Composer: `arfaram/ezplatform-activities-log` · PHP ^7.3 · License: GPL-2.0-only · PHP · Fork of `arfaram/ezplatform-activities-log`

  </details>

- [ibexa-dataflow-bundle](https://github.com/se7enxweb/ibexa-dataflow-bundle) - Ibexa DataflowBundle is a bundle integrating Code Rhapsodie Dataflow bundle into Ibexa 4.0+. Dataflows can be piloted from an interface integrated into the Ibexa backoffice.

  <details><summary>🤝 Official Community Project</summary>

  The UI lets you create workflow processes from any defined DataflowTypes, and set options to each.

  Please refer to the Code-Rhapsodie Dataflow Bundle installation guide.

  Please refer to the Code-Rhapsodie Dataflow Bundle Queue section.

  Composer: `code-rhapsodie/ibexa-dataflow-bundle` · PHP ^8.1 · License: MIT · PHP · Fork of `code-rhapsodie/ibexa-dataflow-bundle`

  </details>

- [ibexa-fieldtype-external-video](https://github.com/se7enxweb/ibexa-fieldtype-external-video) - Repository of the ibexa-fieldtype-external-video project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/ibexa-fieldtype-external-video` · PHP ^7.4 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-fieldtype-external-video`

  </details>

- [ibexa-fieldtype-html-text](https://github.com/se7enxweb/ibexa-fieldtype-html-text) - Html text field type for Ibexa CMS offers the possibility to render WYSIWYG field both on the frontend and in Ibexa administration.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/ibexa-fieldtype-html-text` · PHP ^8.1 · License: GPL-2.0-only · JavaScript · Fork of `netgen/ibexa-fieldtype-html-text`

  </details>

- [ibexa-location-relationlist-fieldtype](https://github.com/se7enxweb/ibexa-location-relationlist-fieldtype) - This Ibexa dxp v.4.x bundle allow developer to add relation to location instead of content.

  <details><summary>🤝 Official Community Project</summary>

  Ibexa standard Content relations (multiple)fieldtype provides always the main location Id of selected contents which can be a bottleneck if you need to provide content links in multisites setup.

  Composer: `arfaram/ibexa-location-relationlist-fieldtype` · PHP ≥ 7.4 · License: GPL-2.0-only · PHP · Fork of `arfaram/ibexa-location-relationlist-fieldtype`

  </details>

- [ibexa-search-filter](https://github.com/se7enxweb/ibexa-search-filter) - Repository of the ibexa-search-filter project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/ibexa-search-filter` · PHP ^8.0 · License: GPL-2.0-or-later · PHP · Fork of `netgen/ibexa-search-filter`

  </details>

- [NetgenAdminUIBundle](https://github.com/se7enxweb/NetgenAdminUIBundle) - Netgen Admin UI (Maintained by 7x) which implements an alternate administration UI for eZ Platform, based on Exponential administration interface. Original Documentation at netgen.io.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Admin UI implements an alternate administration UI for eZ Platform, based on Exponential administration interface.

  Netgen Admin UI requires a fully functional Exponential Community 2014.12 (Netgen Variant), Exponential 5 or eZ Platform with Legacy Bridge so make sure you have it installed and fully configured before installing Netgen Admin UI.

  Composer: `se7enxweb/admin-ui-bundle` · PHP ^7.4 or ^8.1 · License: GPL-2.0-or-later · Smarty · Fork of `netgen/NetgenAdminUIBundle` · [Packagist](https://packagist.org/packages/se7enxweb/admin-ui-bundle)

  </details>

- [personalization-client](https://github.com/se7enxweb/personalization-client) - Repository of the personalization-client project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `ibexa/personalization-client` · PHP ^7.4 · License: (GPL-2.0-only or proprietary) · PHP · Fork of `ibexa/personalization-client`

  </details>

- [product-catalog-date-attribute](https://github.com/se7enxweb/product-catalog-date-attribute) - This package contains the product-catalog-date-attribute functionality for Ibexa DXP.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `adamwojs/product-catalog-date-attribute` · PHP ^7.4 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `arfaram/product-catalog-date-attribute`

  </details>

- [summit-2025-collaboration](https://github.com/se7enxweb/summit-2025-collaboration) - Code for the Collaboration presentation during Ibexa Summit 2025.

  <details><summary>☑️ Officially Approved</summary>

  It's based on Ibexa Commerce 4.6 and implements the shareable cart POC.

  PHP ≥ 8.3 · License: proprietary · JavaScript · Fork of `ibexa/summit-2025-collaboration`

  </details>

- [summit-2025-creating-field-type](https://github.com/se7enxweb/summit-2025-creating-field-type) - Code for the Creating Field Type presentation during Ibexa Summit 2025.

  <details><summary>☑️ Officially Approved</summary>

  It's based on Ibexa Experience 4.6 and adds custom field type.

  Composer: `ibexa/experience-skeleton` · PHP ≥ 7.4 · License: proprietary · JavaScript · Fork of `ibexa/summit-2025-creating-field-type`

  </details>

- [summit-2025-http-caching](https://github.com/se7enxweb/summit-2025-http-caching) - The code in this repo was used for the presentation "The Art of Caching" at Ibexa Summit 2025.

  <details><summary>☑️ Officially Approved</summary>

  The repo has two branches: - main: Code when the presentation started. - solution: Fixes problems that were discussed during the presentation.

  When installing it, you may follow our general and official installation documentation outlined in the "Installation" chapter.

  Ps : Modifying your hosts file as mentioned above might not be needed as some systems will automatically resolve .localhost.

  Composer: `ibexa/experience-skeleton` · PHP ≥ 7.4 · License: proprietary · Twig · Fork of `ibexa/summit-2025-http-caching`

  </details>

- [summit-2025-private-ai](https://github.com/se7enxweb/summit-2025-private-ai) - This is a Symfony Flex website skeleton allowing installation of all editions of Ibexa DXP and Ibexa Open Source.

  <details><summary>☑️ Officially Approved</summary>

  For installation instructions of Ibexa DXP see either the official documentation or packages for specific editions: Ibexa Headless Ibexa Experience  Ibexa Commerce

  For installation instructions of Ibexa Open Source see ibexa/oss package.

  Composer: `ibexa/experience-skeleton` · PHP ≥ 8.1 · License: proprietary · JavaScript · Fork of `ibexa/summit-2025-private-ai`

  </details>

### Ibexa 3 and eZ Platform 3

Bundles for eZ Platform 3 and Ibexa 3 (ezsystems/ezplatform-kernel, ibexa/* 3.x).

- [admin-ui](https://github.com/se7enxweb/admin-ui) - This repository is dedicated to the Ibexa Admin UI Bundle, which contains all the necessary parts to run the Ibexa DXP Back Office interface.

  <details><summary>✅ Officially Supported</summary>

  This package is part of Ibexa DXP. To use this package, install Ibexa DXP.

  Composer: `se7enxweb/admin-ui` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/admin-ui`

  </details>

- [ezplatform-advanced-search](https://github.com/se7enxweb/ezplatform-advanced-search) - Repository of the ezplatform-advanced-search project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/ezplatform-advanced-search` · PHP ≥ 7.4 · License: GPL-2.0-only · PHP · Fork of `netgen/ezplatform-advanced-search`

  </details>

- [ezplatform-automated-translation](https://github.com/se7enxweb/ezplatform-automated-translation) - Repository of the ezplatform-automated-translation project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `ezsystems/ezplatform-automated-translation` · PHP ^7.3 · License: GPL-2.0 · PHP · Fork of `Novactive/ezplatform-automated-translation`

  </details>

- [ezplatform-com](https://github.com/se7enxweb/ezplatform-com) - Choose.exponential.earth - The Exponential Developer Hub for the Open Source PHP CMS Exponential Platform.

  <details><summary>☑️ Officially Approved</summary>

  Current eZ Platform v2 is the 7th generation of Exponential, it is built on top of the Symfony 3.4LTS framework (Full Stack). It has been in development since 2011, and integral part of the Exponential Platform 5.x as "Platform stack" since 2012.

  NOTE: For simplified installation, consider using eZ Launchpad which takes care of the whole server setup for you.

  Composer: `ezsystems/ezplatform` · PHP ^7.1 · License: GPL-2.0-only · Shell · Fork of `ezsystems/ezplatform-com`

  </details>

- [ezplatform-content-variables](https://github.com/se7enxweb/ezplatform-content-variables) - Fork to contribute.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides a way to manage content variables. Basically, those are placeholders you can use anywhere in your content (in any field types). And they will be replaced with actual values during the page rendering.

  All the content variables are grouped in the collections. So first you would need to define those collections. To do so, open an eZ Platform admin interface and go to "Content &gt; Variables". And create a first content variables collection.

  Composer: `contextualcode/ezplatform-content-variables` · PHP ≥ 7.1 · License: GPL-2.0-only · PHP · Fork of `Novactive/ezplatform-content-variables`

  </details>

- [ezplatform-demo](https://github.com/se7enxweb/ezplatform-demo) - Fork of "ezplatform" meta repository, contains code and dependencies for demo distribution of eZ Platform. Not recommended for a clean install for new projects, but great for observation and learning!

  <details><summary>☑️ Officially Approved</summary>

  This repository contains the discontinued example website for eZ Platform. A currently-maintained demo website is available at ezplatform-ee-demo.

  Do not use the demo website as a basis for your projects. Use the clean eZ Platform instead.

  Current eZ Platform v2 is the 7th generation of Exponential, it is built on top of the Symfony 3.4LTS framework (Full Stack). It has been in development since 2011, and integral part of the Exponential Platform 5.x as "Platform stack" since 2012.

  Composer: `ezsystems/ezplatform-demo` · PHP ^7.3 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-demo`

  </details>

- [ezplatform-drafts-tools](https://github.com/se7enxweb/ezplatform-drafts-tools) - Repository of the ezplatform-drafts-tools project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `arfaram/ezplatform-drafts-tools` · PHP ^7.3 · License: GPL-2.0 · PHP · Fork of `arfaram/ezplatform-drafts-tools`

  </details>

- [ezplatform-hubspot](https://github.com/se7enxweb/ezplatform-hubspot) - Social Hubspot Bundle for eZ Platform3.0+.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `arfaram/ezplatform-hubspot` · PHP ^7.3 · License: MIT · PHP · Fork of `arfaram/ezplatform-hubspot`

  </details>

- [ezplatform-i18n-en_US](https://github.com/se7enxweb/ezplatform-i18n-en_US) - This repository contains the english (United States) eZ Platform translations.

  <details><summary>☑️ Officially Approved</summary>

  If you want to contribute to eZ Platform translation, you should go to the eZ Platform I18n project on GitHub or directly on eZ Platform project on Crowdin.

  Composer: `ezplatform-i18n/ezplatform-i18n-en_us` · License: GPL-2.0 · Fork of `ezplatform-i18n/ezplatform-i18n-en_US`

  </details>

- [ezplatform-omnibox](https://github.com/se7enxweb/ezplatform-omnibox) - Omnibox search for Ibexa DXP (eZ Platform) backend.

  <details><summary>🤝 Official Community Project</summary>

  This command requires you to have Composer installed globally, as explained in the installation chapter of the Composer documentation.

  ezplatform-omnibox overwrites top_navigation.html.twig template, so you have to switch design from admin to omnibox.

  Composer: `adamwojs/ezplatform-omnibox` · PHP ^7.3 or 8.0 · License: GPL-2.0-only · PHP · Fork of `crevillo/ezplatform-omnibox`

  </details>

- [ezplatform-query-fieldtype-original](https://github.com/se7enxweb/ezplatform-query-fieldtype-original) - This Field Type will let a content manager map an executable Repository Query to a Field.

  <details><summary>☑️ Officially Approved</summary>

  Example use-cases: - a place.nearby_places field that returns Place items less than X kilometers away from the current content, based on its own location field - a gallery.images field that returns Image items that are children of the current gallery item's ...

  The idea is to move content and structure logic implemented in controllers and templates to the repository itself.

  In the Field Definition settings, select a Query Type from the list, as well as the content type that is returned by that field.

  Composer: `ezsystems/ezplatform-query-fieldtype` · PHP ^7.3 · License: GPL-2.0 · PHP · Fork of `bdunogier/ezplatform-query-fieldtype-original`

  </details>

- [ezplatform-rest](https://github.com/se7enxweb/ezplatform-rest) - Repository containing eZ Platform REST API.

  <details><summary>✅ Officially Supported</summary>

  This bundle adds REST remote API to Ibexa DXP and Ibexa Open Source. See the official documentation or REST API Reference to learn more.

  Composer: `se7enxweb/ezplatform-rest` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-rest`

  </details>

- [ezplatform-sylius](https://github.com/se7enxweb/ezplatform-sylius) - EZ Platform and Sylius eCommerce integration.

  <details><summary>☑️ Officially Approved</summary>

  This is a proof of concept integration of eZ Platform & Sylius eCommerce. eZ Platform being a really good CMS, and Sylius being a really good eCommerce solution, both running on Symfony full stack framework, and considering the fact that there is no quality ...

  Here both, eZ Platform and Sylius, run on same Symfony full stack instance. A bundle exists to assist the integration, by implementing custom user providers that make it possible to connect the users together.

  Composer: `netgen/ezplatform-sylius` · PHP ^7.2 · License: GPL-2.0-only · Shell · Fork of `netgen/ezplatform-sylius`

  </details>

- [mediata-ezpage-fieldtype-bundle](https://github.com/se7enxweb/mediata-ezpage-fieldtype-bundle) - Exponential Platform v4 / Ibexa4 eZ Flow / eZ Page FieldType Bundle (Tested as working) via 7x NG Admin UI and Pure Symfony Ibexa4 Use. Great for Developers using eZ Flow!

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/mediata-ezpage-fieldtype-bundle` · PHP ^7.4 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/mediata-ezpage-fieldtype-bundle)

  </details>

- [NetgenEzFormsBundle](https://github.com/se7enxweb/NetgenEzFormsBundle) - Integration of Symfony's Form component with Exponential / eZ Platform Public API.

  <details><summary>🤝 Official Community Project</summary>

  Integration of Symfony's Form component with eZ Platform Public API

  Composer: `se7enxweb/ez-forms-bundle` · PHP ^7.3 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenEzFormsBundle`

  </details>

- [translations](https://github.com/se7enxweb/translations) - Repository of the translations project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/translations` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/translations`

  </details>

- [user](https://github.com/se7enxweb/user) - Repository dedicated to Ibexa DXP and Ibexa Open Source User management.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/user` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/user`

  </details>

### eZ Platform 2

Bundles for eZ Platform 2 (ezsystems/ezpublish-kernel 7.x).

- [AlmaviaCXCalameoBundle](https://github.com/se7enxweb/AlmaviaCXCalameoBundle) - Repository of the AlmaviaCXCalameoBundle project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `almaviacx/calameobundle` · PHP ^7.2 · License: MIT · PHP · Fork of `Novactive/AlmaviaCXCalameoBundle`

  </details>

- [CjwMultiSiteBundle](https://github.com/se7enxweb/CjwMultiSiteBundle) - Allows multiple fully independant sites within a single eZ Platform installation.

  <details><summary>🤝 Official Community Project</summary>

  CjwMultiSiteBundle allows multiple fully independant sites within a single eZ Platform installation

  CjwMultiSiteBundle requires eZ Platform with LegacyBridge installed. Currently, provides the easiest installation. Please test the installation before proceeding.

  We strongly recommend (and assume) that to be installed. Please follow the installation instructions closely and test the installation before proceeding.

  CjwMultiSiteBundle can be installed via composer. See Resources/doc/installation.md for instructions. Note that some manual tweaks are necessary.

  Composer: `cjw-network/multisite-bundle` · License: GPL-2.0 · PHP · Fork of `cjw-network/CjwMultiSiteBundle`

  </details>

- [CommentsBundle](https://github.com/se7enxweb/CommentsBundle) - Comment bundle for eZ Platform integrating with Disqus & Facebook and allowing custom integrations.

  <details><summary>🤝 Official Community Project</summary>

  CommentsBundle is an versatile bundle for eZ Platform (v7 for eZ Platform 2.5, v6 for eZ Platform 1.x, and v5 for Exponential Platform 5.x) making commenting easy.

  CommentsBundle is provider based. This means that it is open to any kind of commenting system.

  CommentsBundle currently works with the following commenting systems: Disqus Facebook comments

  Composer: `ezsystems/comments-bundle` · PHP ^7.1 · License: GPL-2.0 · PHP · Fork of `ezsystems/CommentsBundle`

  </details>

- [cookbook-bundle](https://github.com/se7enxweb/cookbook-bundle) - Exponential Platform / eZ Platform Cookbook Examples. Good Docs!

  <details><summary>☑️ Officially Approved</summary>

  Cookbook bundle aims to: - Provide full working examples of eZ Platform API use - Serve as a reusale set of commands you can use when you need to during development

  1.0 on this bundle aims to work across Exponential Platform 5.4 and eZ Platform 1.7 / 1.13 / 2.5.

  Follow the instructions that show up on the screen to have fully working clean install of eZ Platform.

  Follow the instructions that show up on the screen to have fully working clean install of CookbookBundle.

  Composer: `ezsystems/cookbook-bundle` · PHP ^5.6 or ^7.0 · License: GPL-2.0 · PHP · Fork of `ezsystems/cookbook-bundle`

  </details>

- [EdgarEzTFABundle](https://github.com/se7enxweb/EdgarEzTFABundle) - Repository of the EdgarEzTFABundle project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `edgar/ez-tfa-bundle` · PHP ≥ 7.1 · License: GPL-2.0 · PHP · Fork of `Novactive/EdgarEzTFABundle`

  </details>

- [EdgarEzUIAuditBundle](https://github.com/se7enxweb/EdgarEzUIAuditBundle) - This bundle offers interface to configure and exploit information provided when content created, deleted ...

  <details><summary>🤝 Official Community Project</summary>

  Composer: `edgar/ez-uiaudit-bundle` · PHP ≥ 7.1 · License: GPL-2.0-only · PHP · Fork of `brookinsconsulting/EdgarEzUIAuditBundle`

  </details>

- [EdgarEzUICronBundle](https://github.com/se7enxweb/EdgarEzUICronBundle) - Repository of the EdgarEzUICronBundle project.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `edgar/ez-uicron-bundle` · PHP ≥ 7.1 · License: GPL-2.0-only · PHP · Fork of `Novactive/EdgarEzUICronBundle`

  </details>

- [EmbedTagBundle](https://github.com/se7enxweb/EmbedTagBundle) - Exponential 5 bundle providing custom tags for embedding content (YouTube, Vimeo, DailyMotion...).

  <details><summary>🤝 Official Community Project</summary>

  Exponential 5 bundle providing custom tags for XmlText FieldType, allowing to embed external content. It is compatible with Exponential 5.3 / 2014.03 and superior.

  Composer: `lolautruche/embedtag-bundle` · License: MIT · PHP · Fork of `lolautruche/EmbedTagBundle`

  </details>

- [ezdatabasemigrationschema](https://github.com/se7enxweb/ezdatabasemigrationschema) - This bundle comes with several commands to export, import and drop database table(s) using schema files during or after site development. It allows you also to add data to your tables.

  <details><summary>🤝 Official Community Project</summary>

  Basically, you can use DoctrineMigrationsBundle or KaliopMigrationBundle to achieve database migration but this bundle uses the doctrine-dbal-schema bundle(used only during eZ Platform installation) and coming with ezplatform v2.5.

  This command imports custom schema definition and you have to add the schema file path in parameters.yml

  You can find a schema example in bundle/doc/schema.yml or the legacy ezplatform schema.yaml

  Composer: `arfaram/ezdatabasemigrationschema` · PHP ^7.1 · License: GPL-2.0-only · PHP · Fork of `arfaram/ezdatabasemigrationschema`

  </details>

- [EzMatrixFieldTypeBundle](https://github.com/se7enxweb/EzMatrixFieldTypeBundle) - Bundle that aims to provide ezmatrix field type for Exponential Platform 5.x and higher.

  <details><summary>🤝 Official Community Project</summary>

  Bundle provides ezmatrix field type for Exponential Platform 5.x and higher

  Project is in incubation (stabilization) to be bundled with Exponential Platform and supported by eZ Systems, when that happens project will be moved to ezsystems organization and made part of future Exponential Platform releases.

  Composer: `ezsystems/ez-matrix-bundle` · PHP ^5.6 or ^7.0 · License: GPL-2.0 · PHP · Fork of `brookinsconsulting/EzMatrixFieldTypeBundle`

  </details>

- [ezmenubundle](https://github.com/se7enxweb/ezmenubundle) - EzPlatformMenuBundle is a bundle to create multi level navigation in eZ frontend Applications. This bundle is using KnpMenuBundle.

  <details><summary>🤝 Official Community Project</summary>

  EzPlatformMenuBundle allows you to create multi level navigation. This bundle is Event driven and implemented on the same way like the backend navigation and is siteaccess aware.

  Composer: `arfaram/ezmenubundle` · PHP ^7.1 · License: GPL-2.0-only · PHP · Fork of `arfaram/ezmenubundle`

  </details>

- [ezplatform-graphql-bundle](https://github.com/se7enxweb/ezplatform-graphql-bundle) - GraphQL server for eZ Platform, the open source Symfony CMS.

  <details><summary>🤝 Official Community Project</summary>

  This Symfony bundle adds a GraphQL server to eZ Platform, the Open Source CMS. It exposes two endpoints.

  A graph of the repository's domain. It exposes the domain modelled using the repository, based on content types groups, content types and fields definitions. Use it to implement apps or sites dedicated to a given repository structure.

  Warning: this feature requires extra configuration steps. See the Domain Schema documentation.

  Composer: `ezsystems/ezplatform-graphql` · License: MIT · PHP · Fork of `bdunogier/ezplatform-graphql-bundle`

  </details>

- [ezplatform-graphql-page](https://github.com/se7enxweb/ezplatform-graphql-page) - EZ Platform Enterprise GraphQL integration for the Page FieldType.

  <details><summary>🤝 Official Community Project</summary>

  This package integrates the eZ Platform Enterprise page features into the GraphQL API.

  The schema generator will create one type for each defined block type: EmbedPageBlock, HeroPageBlock... those types have a field for each attribute defined for the block.

  When querying a page field, you will get access to zones, and the zone's blocks. Each block will have its own type, allowing you test for fragments, and choose which properties to query from each block.

  Composer: `ezsystems/ezplatform-graphql-page` · PHP ≥ 7.1 · License: GPL-2.0 · PHP · Fork of `ezsystems/ezplatform-graphql-page`

  </details>

- [ezplatform-socialloginbundle](https://github.com/se7enxweb/ezplatform-socialloginbundle) - EZ Platform is the 6th generation of Exponential, it is built on top of the Symfony framework (Full Stack). It has been in development since 2011, and integral part of the Exponential Platform 5.x as "Platform stack" ...

  <details><summary>🤝 Official Community Project</summary>

  eZ Platform is the 6th generation of Exponential, it is built on top of the Symfony framework (Full Stack). It has been in development since 2011, and integral part of the Exponential Platform 5.x as "Platform stack" since 2012.

  The Exponential 5 repository, mostly maintained for backwards compatibility, integrates Exponential Legacy.

  TL;DR: supported PHP versions are 5.5, 5.6 and 7.0 (for dev use), using mod_php or php-fpm, and either MySQL 5.5/5.6 or MariaDB 5.5/10.0.

  Composer: `ezsystems/ezplatform` · PHP ~5.5 or ~7.0 · License: GPL-2.0 · Shell · Fork of `crevillo/ezplatform-socialloginbundle`

  </details>

- [ezplatform-ui-2.0-introduction](https://github.com/se7enxweb/ezplatform-ui-2.0-introduction) - Repo for introduction of v2 UI, "v2_extending_admin" for latests up to-date v2.x steps, for other previews see "v2.$x_extending_$y" branches.

  <details><summary>☑️ Officially Approved</summary>

  eZ Platform v2 is the 7th generation of Exponential, it is built on top of the Symfony 3.4LTS framework (Full Stack). It has been in development since 2011, and integral part of the Exponential Platform 5.x as "Platform stack" since 2012.

  TL;DR: supported PHP versions are 7.1 and up, using php-fpm or mod_php, and either MySQL 5.5/5.6 or MariaDB 10.0/10.1.

  Composer: `ezsystems/ezplatform` · PHP ^7.1 · License: GPL-2.0-only · Shell · Fork of `ezsystems/ezplatform-ui-2.0-introduction`

  </details>

- [EzPriceBundle](https://github.com/se7enxweb/EzPriceBundle) - Support for products price in Exponential 5.x.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `ezcommunity/ez-price-bundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `crevillo/EzPriceBundle`

  </details>

- [ezsiteaccessmatchers-bundle](https://github.com/se7enxweb/ezsiteaccessmatchers-bundle) - EZ platform Bundle providing additional siteaccess matchers.

  <details><summary>🤝 Official Community Project</summary>

  This Exponential bundle provides additional siteaccess matchers, usefull for mapping siteacesses with Platform.sh dynamic environments urls.

  Composer: `novactive/ezsiteaccessmatchers-bundle` · License: MIT · PHP · Fork of `Novactive/ezsiteaccessmatchers-bundle`

  </details>

- [ezsmartcacheclear-bundle](https://github.com/se7enxweb/ezsmartcacheclear-bundle) - This eZ Platform bundle intends to provide an Exponential like smart cache clearing mechanisme.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `novactive/ezsmartcacheclear-bundle` · License: MIT · PHP · Fork of `Novactive/ezsmartcacheclear-bundle`

  </details>

- [ezsocialloginbundle](https://github.com/se7enxweb/ezsocialloginbundle) - Social login for eZ Platform.

  <details><summary>🤝 Official Community Project</summary>

  The eZ Social Login Bundle adds support for authenticating users via OAuth1.0a or OAuth2 in eZ Platform.

  It just uses HwiOauthBundle, so you can refer to this documentation bundle to know how it internally works.

  You can use any of the social networks listed in HwiOauthBundle documentation. Please refer to that bundle in order to know how you can configure any of them.

  Enable the bundle in the kernel, you will also need to enable HwiOauthBundle

  Composer: `crevillo/ezsocialloginbundle` · License: GPL-2.0 · PHP · Fork of `crevillo/ezsocialloginbundle`

  </details>

- [NetgenEzSyliusBundle](https://github.com/se7enxweb/NetgenEzSyliusBundle) - Bundle supporting integration of eZ Platform & Sylius eCommerce.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/ez-sylius-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenEzSyliusBundle`

  </details>

- [NovaeZFormBuilderMigrationBundle](https://github.com/se7enxweb/NovaeZFormBuilderMigrationBundle) - Bundle to ease the migration from ezstudio-form-builder forms to ezplatform-form-builder forms.

  <details><summary>🤝 Official Community Project</summary>

  Run the command following command to re-create eZStudio Form builder forms as content.

  The content_type_identifier and field_identifier command options allow to change which content type is used to create the contents.

  Composer: `novactive/ezformbuildermigrationbundle` · PHP ^7.2 · License: MIT · PHP · Fork of `Novactive/NovaeZFormBuilderMigrationBundle`

  </details>

- [NovaeZSiteAccessFactoryBundle](https://github.com/se7enxweb/NovaeZSiteAccessFactoryBundle) - EZ Platform SiteAccess Factory Bundle: A bundle that creates SiteAccess on the fly.

  <details><summary>🤝 Official Community Project</summary>

  Novactive eZ SiteAccess Factory Bundle is an eZPlatform bundle that will allow you to create SiteAccess (website) on the fly on top of an existing eZ Platform instance.

  Site Access creation might be complex sometimes, but can also be really simple when you are doing a Web Factory.

  The bundle introduces a new Entity called "Site Configuration". A Site Configuration describes a SiteAccess with information like: - languages - name - design - etc.

  Then, thanks to a State Machine and a new Tab in the Admin Interface, this workflow is possible

  Composer: `novactive/ezsiteaccessfactorybundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZSiteAccessFactoryBundle`

  </details>

- [PlatformUIBundle](https://github.com/se7enxweb/PlatformUIBundle) - Main Bundle to provide YUI based editorial/admin UI for eZ Platform v1 on top of REST API (In v2 replaced by ezplatform-admin-ui, a pure Symfony based admin ui).

  <details><summary>☑️ Officially Approved</summary>

  PlatformUIBundle is a bundle for eZ Platform providing a web application to manage your content and administrate your eZ Platform install.

  If you find a bug, please create an issue in JIRA and don't forget to add as much details as you can (steps to reproduce, OS and browser(s) versions, ...) and to put PlatformUI (Admin UI & Content IU) in the Component/s field.

  If you discover a security issue, please see how to responsibly report such issues on

  eZ Platform 1.0 (2015.11) or higher are required to run the PlatformUI.

  Composer: `ezsystems/platform-ui-bundle` · License: GPL-2.0-only · JavaScript · Fork of `ezsystems/PlatformUIBundle`

  </details>

- [ProductCategoryBundle](https://github.com/se7enxweb/ProductCategoryBundle) - Support for Product Categories in eZ 5.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `crevillo/product-category-bundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `crevillo/ProductCategoryBundle`

  </details>

- [UniqueDatatypesBundle](https://github.com/se7enxweb/UniqueDatatypesBundle) - Exponential 5 bundle providing unique datatypes by wrapping the legacy ezuniquedatatypes extension.

  <details><summary>🤝 Official Community Project</summary>

  Exponential 5/Platform bundle wrapping eZ Unique Datatypes extension for Exponential 4.0.

  This is a collection of common datatypes whose validation has been extended so to verify their uniqueness within given content object attribute. Otherwise, these datatypes behave exactly as their prototypes.

  Fields using these datatypes can be displayed using the Symfony stack. To edit them you need to use the legacy stack.

  Composer: `eab/unique-datatypes-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/UniqueDatatypesBundle`

  </details>

### eZ Platform 1

Bundles for eZ Platform 1 (ezsystems/ezpublish-kernel 6.x).

- [DemoBundle](https://github.com/se7enxweb/DemoBundle) - Represent a front end web site on Exponential 5, for newer examples for eZ Platform see ezplatform-demo.

  <details><summary>☑️ Officially Approved</summary>

  DemoBundle represent a demo front-end website with Exponential 5

  Composer: `ezsystems/demobundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · JavaScript · Fork of `ezsystems/DemoBundle`

  </details>

- [EabImageFilterBundle](https://github.com/se7enxweb/EabImageFilterBundle) - Exponential 5 bundle for image variation filters.

  <details><summary>🤝 Official Community Project</summary>

  Based on Image aliases and filters in Exponential 5.4+. Many thanks Thiago for this useful tutorial!

  Composer: `eab/image-filter-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/EabImageFilterBundle`

  </details>

- [EzCDNBundle](https://github.com/se7enxweb/EzCDNBundle) - This bundle aims to replace or add CDN domain to specific resource provided by web page.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `smile/ez-cdn-bundle` · PHP ~5.6 or ~7.0 · License: GPL-3.0 · PHP · Fork of `Smile-SA/EzCDNBundle`

  </details>

- [hybrid-platform-ui](https://github.com/se7enxweb/hybrid-platform-ui) - Repository of the hybrid-platform-ui project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `ezsystems/hybrid-platform-ui` · PHP ^7.0 · License: GPL-2.0 · PHP · Fork of `ezsystems/hybrid-platform-ui`

  </details>

- [NetgenEzSocialConnectBundle](https://github.com/se7enxweb/NetgenEzSocialConnectBundle) - Integration of HWIOAuth bundle for social login with eZ Platform / Exponential.

  <details><summary>🤝 Official Community Project</summary>

  As the impact of social media grows, most sites like to provide login via social networks like Facebook and Twitter. This bundle makes use of HWIOAuthBundle to provide the ability to log in to eZPublish-based sites via social networks.

  Composer: `netgen/ez-social-connect` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenEzSocialConnectBundle`

  </details>

- [NetgenOpenWeatherMapBundle](https://github.com/se7enxweb/NetgenOpenWeatherMapBundle) - Netgen OpenWeatherMap Bundle is an Exponential / eZ Platform bundle for working with API.

  <details><summary>🤝 Official Community Project</summary>

  Netgen OpenWeatherMap Bundle is an eZ Platform bundle for working with API.

  Composer: `netgen/open-weather-map-bundle` · PHP ~5.6 or ~7.0 or ~7.1 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenOpenWeatherMapBundle`

  </details>

- [NetgenRSSFeedBundle](https://github.com/se7enxweb/NetgenRSSFeedBundle) - This bundle implements RSS feed feature in eZ Platform stack.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/rss-feed-bundle` · PHP ~5.6 or ~7.0 or ~7.1 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenRSSFeedBundle`

  </details>

- [pvrEzCommentBundle](https://github.com/se7enxweb/pvrEzCommentBundle) - The pvrEzCommentBundle adds support for comments for Exponential 5.

  <details><summary>🤝 Official Community Project</summary>

  adds support for comments for eZ Platoform and eZ Studio &gt;= 1.7. This is an evolution from original extension eZComments available on legacy stack.

  Important note: the master of this repository is containing current development in order to work with newest eZ Platform / Studio version. If you are looking to run this bundle into Exponential 5.x, please switch to tag 1.x

  Composer: `dspe/pvrezcommentbundle` · PHP ≥ 5.4 · License: MIT · JavaScript · Fork of `dspe/pvrEzCommentBundle`

  </details>

### Platform 5 (Symfony kernel 5.x)

Bundles for the first Symfony-based kernel line (ezsystems/ezpublish-kernel 5.x).

- [EabFancyGalleryBundle](https://github.com/se7enxweb/EabFancyGalleryBundle) - A simple gallery bundle for Exponential, using FancyBox.

  <details><summary>🤝 Official Community Project</summary>

  Composer will install the bundle and its dependencies into vendors.

  ECMDERR Failed to execute "Git ls-remote --tags --heads Git://github.com/fancyapps/fancyBox.git", exit code of #128 fatal: unable to connect to github.com

  With this second method make sure that your bundle is loaded after EabFancyGalleryBundle.

  You can also override the templates by copying Resources/config/override.yaml into your own bundle's configuration and changing the controllers or templates (hint: change the keys e.g. change image: to image_override:).

  Composer: `eab/fancy-gallery-bundle` · PHP · Fork of `eab-dev/EabFancyGalleryBundle`

  </details>

- [ez-class-select-bundle](https://github.com/se7enxweb/ez-class-select-bundle) - Exponential 5 / eZPlatform fieldtype to allow for the selection of classes.

  <details><summary>🤝 Official Community Project</summary>

  This bundle adds a Field Type to allow for the selection of classes

  There are no front end templates made as of yet as it has only been used for back end purposes to allow the editor to select classes for filtering items.

  Composer: `kaliop/classselectbundle` · License: GPL · PHP · Fork of `kaliop-uk/ez-class-select-bundle`

  </details>

- [ezfindsearchenginebundle](https://github.com/se7enxweb/ezfindsearchenginebundle) - An eZPublish5 / eZPlatform bundle that wraps the legacy eZFind extension to allow using Solr via the eZ5 API.

  <details><summary>🤝 Official Community Project</summary>

  This bundle introduces a wrapper around the legacy eZFind search engine, making it available to developers with the same search API available by default in Exponential 5.

  For more advanced features, you can swap the Query object with one of a more specific class. This allows you to set more query parameters, f.e. to speed up the execution of the query by disabling unneeded features

  The bundle utilises a series of 'handlers' to convert the search Query into legacy search configuration to be sent to Solr.

  Composer: `kaliop/ezfindsearchenginebundle` · PHP ≥ 5.6 · License: GPL-2.0 · PHP · Fork of `kaliop-uk/ezfindsearchenginebundle`

  </details>

- [ezforms-bundle](https://github.com/se7enxweb/ezforms-bundle) - Flexible way to associate Symfony forms to Exponential contents.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides a flexible way to associate Symfony forms to Exponential contents.

  NB: this bundle does not provide out of the box forms in Exponential, it rather gives you tools to easily define custom forms and leverage Exponential's content tree to access or configure those forms.

  Detailed documentation is available in the Resources/doc folder When upgrading, don't forget to take a look at the notes on backwards compatibility

  Composer: `heliopsis/ezforms-bundle` · License: GPL-2.0 · PHP · Fork of `heliopsis/ezforms-bundle`

  </details>

- [EzQueryTypeBackportBundle](https://github.com/se7enxweb/EzQueryTypeBackportBundle) - Backport of the eZ Platform QueryType feature to Exponential 5.

  <details><summary>🤝 Official Community Project</summary>

  EzQueryTypeBackportBundle is a backport of the eZ Platform QueryType feature.

  To define a new QueryType, you need to create a class that implements the QueryType interface, and register it as such in the service container.

  Composer: `lolautruche/ez-querytype-backport-bundle` · License: GPL-2.0 · PHP · Fork of `lolautruche/EzQueryTypeBackportBundle`

  </details>

- [InlinePdfBundle](https://github.com/se7enxweb/InlinePdfBundle) - An Exponential bundle providing routing and a controller for inline display of PDF files with friendly URL aliases.

  <details><summary>🤝 Official Community Project</summary>

  An Exponential bundle providing routing and a controller that enables inline display of PDF files with friendly URL aliases.

  Suppose a page has a field that contains a binary file called My document.pdf. You can access an inline version of the PDF using

  There is no support for external file storage. The file is assumed to be stored in the Exponential file tree.

  Composer: `eab/inline-pdf-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/InlinePdfBundle`

  </details>

- [MatrixFieldTypeBundle](https://github.com/se7enxweb/MatrixFieldTypeBundle) - Repo for Joe to contribute initial eZ Matrix FieldType bundle.

  <details><summary>🤝 Official Community Project</summary>

  To add an attribute of this FieldType to any of your ContentTypes you need to pass an array of columns as fieldSettings of the FieldDefinition. You may also pass a defaultNRowsvalue to specifiy the default number of rows your matrix will have.

  Columns needs to be an array of associative arrays having id and label as keys provided in the order you want the columns appear in the matrix.

  In order to add value to Matrix Field you need to pass an array of associative arrays. These associative arrays will consists in pairs of columns ids and values

  Composer: `ezsystems/ez-matrix-bundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `crevillo/MatrixFieldTypeBundle`

  </details>

## Documentation

Documentation, tutorials, examples and conference material for the Platform line.

- [CjwSummerCampBundle](https://github.com/se7enxweb/CjwSummerCampBundle) - Stuff for eZ Summercamp 2014.

  <details><summary>🤝 Official Community Project</summary>

  Talk by Donat Fritschy, Webmanufaktur and Ekke Dörre, Coolscreen at eZ Summercamp 2014 in Croatia

  Composer: `cjw-network/summer-camp-bundle` · License: GPL-2.0 · PHP · Fork of `cjw-network/SummerCampBundle`

  </details>

- [EzGfmBundle](https://github.com/se7enxweb/EzGfmBundle) - Bundle example.

  <details><summary>🤝 Official Community Project</summary>

  PHP · Fork of `dspe/EzGfmBundle`

  </details>

- [ezplatform_symfony_react_demo](https://github.com/se7enxweb/ezplatform_symfony_react_demo) - This example is using Symfony with react integratoin using ezplatform as headless CMS. It is more about the CMS capabilities. This is just a basic example on how you can setup react in Symfony application.

  <details><summary>☑️ Officially Approved</summary>

  Notes: - The REST API endpoints which have been used here are hosted at posts and . More infos in: src/Symfony/ReactBundle/Resources/public/js/component/cologne.js where you can switch to your REST endpoint and modify the template in the render function.

  Composer: `symfony/framework-standard-edition` · PHP ≥ 5.5.9 · License: MIT · PHP · Fork of `arfaram/symfony_react_demo`

  </details>

- [Galahad-MailChimp-Synchronizer](https://github.com/se7enxweb/Galahad-MailChimp-Synchronizer) - Lets you synchronize an existing mailing list with MailChimp. The synchronization is one directional (from existing to MailChimp) so it is most useful for keeping MailChimp synced with something like a membership ...

  <details><summary>☑️ Officially Approved</summary>

  PHP · Fork of `eab-dev/Galahad-MailChimp-Synchronizer`

  </details>

- [Ibexa-documentation-developer](https://github.com/se7enxweb/Ibexa-documentation-developer) - Source for the developer documentation for Ibexa DXP (Formerly eZ Platform).

  <details><summary>☑️ Officially Approved</summary>

  This repository is the source for the developer documentation for Ibexa, a digital experience platform that is based on the Symfony Full Stack Framework in PHP.

  To contribute to the documentation, you can open a PR in this repository.

  If you'd like to see Ibexa DXP in your language, you can contribute to the translations.

  The REST API Reference is located in the docs/api/rest_api/rest_api_reference/rest_api_reference.html file, which is generated automatically by the RAML2HTML tool.

  Composer: `ibexa/documentation-developer` · PHP ^8.3 · License: GNU General Public License v2.0 · PHP · Fork of `ibexa/documentation-developer`

  </details>

- [ibexa-documentation-user](https://github.com/se7enxweb/ibexa-documentation-user) - Source for the user documentation for Ibexa DXP.

  <details><summary>☑️ Officially Approved</summary>

  This repository is the source for User Documentation for Ibexa DXP, a digital experience platform that is based on the Symfony Full Stack Framework in PHP.

  To contribute to the documentation, you can open a PR in this repository.

  If you'd like to see Ibexa DXP in your language, you can contribute to the translations.

  After a short while your documentation should be reachable at If it's not, check the output of the command.

  JavaScript · Fork of `ibexa/documentation-user`

  </details>

- [NetgenDocs](https://github.com/se7enxweb/NetgenDocs) - If any of the following steps fail, rerun the commands with sudo.

  <details><summary>☑️ Officially Approved</summary>

  This will build the documentation and place the generated HTML files in build/html directory.

  HTML · Fork of `netgen/NetgenDocs`

  </details>

- [summercamp-2015](https://github.com/se7enxweb/summercamp-2015) - Vagrant setup with Ansible provisioner configured for running Summer Camp 2015 virtual machine.

  <details><summary>☑️ Officially Approved</summary>

  Vagrant base box, with Ansible pull based provisioning to setup all that is required for Summercamp 2015.

  You need to have following installed: - (Vagrant) - (VirtualBox)

  The minimum recommended version of vagrant at the time of writng is 1.7.4

  You will also need to have hardware virtualization option activated in bios, if you have one.

  Jinja · Fork of `netgen/summercamp-2015`

  </details>

- [summercamp-2016](https://github.com/se7enxweb/summercamp-2016) - Repository with all workshops presented at Web Summer Camp 2016.

  <details><summary>☑️ Officially Approved</summary>

  We are aiming to have everything prepared and updated at the moment you download/receive the VirtualBox image, but somethimes last minute changes happen.

  For your convenience there is a run.sh script available in the root of the summercamp repo that will update the workshop (or all of them) if such a situation occurs.

  You can run it without an argument which will in turn setup all the workshops, or you can run it with workshop name as argument, and it will only run setup for that workshop.

  Shell · Fork of `netgen/summercamp-2016`

  </details>

- [summit-2025-rector](https://github.com/se7enxweb/summit-2025-rector) - Ibexa Summit 2025 Rector talk materials.

  <details><summary>☑️ Officially Approved</summary>

  Here you can find materials related to Ibexa Rector talk given during Ibexa Summit 2025 Tech Track.

  Composer: `ibexa/summit-2025-rector` · PHP ≥ 8.3 · License: (GPL-2.0-only or proprietary) · Fork of `ibexa/summit-2025-rector`

  </details>

- [summit-2025-search](https://github.com/se7enxweb/summit-2025-search) - Repository of the summit-2025-search project.

  <details><summary>☑️ Officially Approved</summary>

  PHP · Fork of `ibexa/summit-2025-search`

  </details>

- [websummercamp2022](https://github.com/se7enxweb/websummercamp2022) - A temporary repository containing material for participants of the workshop Asynchronous Applications with Symfony at Web Summer Camp 2022.

  <details><summary>☑️ Officially Approved</summary>

  You can (and should!) code along in this workshop. For this, you will obviously need a laptop computer with your favourite (PHP) development environment setup. I recommend Linux or macOS.

  You should feel comfortable using Docker and Docker Compose for local development. Most of the workshop steps involving Docker will be automated, but when in doubt, you might be required to start and stop containers manually, and possibly edit port mappings ...

  PHP ≥ 8.1 · License: proprietary · PHP · Fork of `meandmymonkey/websummercamp2022`

  </details>

## Tooling and development

Recipes, installers, coding standards, Docker and Vagrant setups, CI workflows and the database translator for Platform projects.

- [code-style](https://github.com/se7enxweb/code-style) - 7x fork of ibexa/code-style for the Exponential Platform DXP 4.6, 5.x and 6.x lines, maintained by 7x.

  <details><summary>✅ Officially Supported</summary>

  Issues and pull requests: The upstream README follows unchanged.

  This package contains Ibexa Coding Standards which are aimed to include plugins for code style tools, plugins for CI, IDE settings, Git hooks, GitHub templates related to contributions, etc.

  This package doesn't follow strict SemVer BC promise due to maintenance reasons. Backward compatibility is guaranteed within a single minor release, instead of a major one.

  Composer: `se7enxweb/code-style` · PHP ≥ 7.4 below 8.8 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/code-style`

  </details>

- [docker-development-setup](https://github.com/se7enxweb/docker-development-setup) - Netgen's Docker Development Setup.

  <details><summary>☑️ Officially Approved</summary>

  Dockerfile · Fork of `netgen/docker-development-setup`

  </details>

- [docker-redis-cluster](https://github.com/se7enxweb/docker-redis-cluster) - Run a Redis cluster behind a HaProxy server.

  <details><summary>☑️ Officially Approved</summary>

  An example configuration for running a Redis cluster behind a load balancer HaProxy.

  HaProxy configuration is auto update via a service discovery tool: Consul. All containers are automaticaly registered to Consul via the registrator. Please read the official documentation to learn more about it.

  Shell · Fork of `dspe/docker-redis-cluster`

  </details>

- [docker-symfony-deprecation-detector](https://github.com/se7enxweb/docker-symfony-deprecation-detector) - A Docker image to run Symfony Deprecation Detector.

  <details><summary>☑️ Officially Approved</summary>

  The working dir into the Docker container is /app by default.

  Default options are : check src/ vendor/ as you can see in the Dockerfile.

  Dockerfile · Fork of `OpencontentCoop/docker-symfony-deprecation-detector`

  </details>

- [eslint-config-ibexa](https://github.com/se7enxweb/eslint-config-ibexa) - If there are is no ui-dev modules, remove corresponding paths from two last commands.

  <details><summary>☑️ Officially Approved</summary>

  Inside bundle directory run yarn install. Everything is ready to use. REMEBER: without this command, neither eslint nor prettier will work in your text editor.

  Change its permissions to executable. Run it from main project directory. It will install modules in all bundles.

  JavaScript · Fork of `ibexa/eslint-config-ibexa`

  </details>

- [ez47-vagrant](https://github.com/se7enxweb/ez47-vagrant) - Works with Vagrant 1.6.2, VirtualBox 4.3.6. This VagrantFile provide all necessary tools to use Exponential 4.7.

  <details><summary>☑️ Officially Approved</summary>

  Fork of `dspe/ez47-vagrant`

  </details>

- [ez5-vagrant](https://github.com/se7enxweb/ez5-vagrant) - Install Exponential 5.x with Vagrant.

  <details><summary>☑️ Officially Approved</summary>

  Works with Vagrant 1.6.2, VirtualBox 4.3.6. This VagrantFile provide all necessary tools to use Exponential 5.x. (Tested on Exponential 5.3)

  Fork of `dspe/ez5-vagrant`

  </details>

- [ezplatform-code-style](https://github.com/se7enxweb/ezplatform-code-style) - This package contains Ibexa Coding Standards which are aimed to include plugins for code style tools, plugins for CI, IDE settings, Git hooks, GitHub templates related to contributions, etc.

  <details><summary>✅ Officially Supported</summary>

  See FAQ for common questions about contributing to Ibexa-related packages.

  Composer: `se7enxweb/ezplatform-code-style` · PHP ≥ 7.1 · License: (GPL-2.0-or-later) · PHP · Fork of `ezsystems/ezplatform-code-style`

  </details>

- [ezplatform-vagrant](https://github.com/se7enxweb/ezplatform-vagrant) - Install eZ Platform on a VM stack built with Vagrant and Ansible.

  <details><summary>☑️ Officially Approved</summary>

  It will take some minutes to download a minimal Debian image (version 9.x) and software packages.

  Jinja · Fork of `dspe/ezplatform-vagrant`

  </details>

- [ezplatform_rest_api_postman](https://github.com/se7enxweb/ezplatform_rest_api_postman) - Repository of the ezplatform_rest_api_postman project.

  <details><summary>☑️ Officially Approved</summary>

  Fork of `arfaram/ezplatform_rest_api_postman`

  </details>

- [ezpublish5universalinstaller](https://github.com/se7enxweb/ezpublish5universalinstaller) - A collection of tools to create deployment scripts for eZPublish5 / eZPlatform.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `kaliop/ezpublish5universalinstaller` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/ezpublish5universalinstaller`

  </details>

- [flex](https://github.com/se7enxweb/flex) - Composer plugin for 7x Symfony (v5.4++).

  <details><summary>✅ Officially Supported</summary>

  Symfony Flex helps developers create Symfony applications, from the most simple micro-style projects to the more complex ones with dozens of dependencies.

  Composer: `se7enxweb/symfony-flex` · PHP ≥ 8.0 · License: MIT · PHP · Fork of `symfony/flex` · [Packagist](https://packagist.org/packages/se7enxweb/symfony-flex)

  </details>

- [flex-test](https://github.com/se7enxweb/flex-test) - Repository of the flex-test project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `crevillo/flex-test` · PHP ^7.4 or ^8.0 · License: TTL-2.0 · PHP · Fork of `crevillo/flex-test`

  </details>

- [gh-workflows](https://github.com/se7enxweb/gh-workflows) - Repository of the gh-workflows project.

  <details><summary>☑️ Officially Approved</summary>

  Shell · Fork of `ibexa/gh-workflows`

  </details>

- [ibexa-docker](https://github.com/se7enxweb/ibexa-docker) - This package contains unsupported Docker building blocks used for some of automated functional testing infrastructure at Ibexa. Feel free to copy it for own use or look to it for some recommended settings.

  <details><summary>☑️ Officially Approved</summary>

  This package contains unsupported Docker building blocks used for some of automated functional testing infrastructure at Ibexa. Feel free to copy it for own use or look to it for some recommended settings.

  This setup currently requires Docker Compose 1.14 and Docker 17.06 or higher. Defaults are set in .env, and files to ignore are set in .dockerignore. By default, .env specifies that the dev setup is used.

  Note: For this and other reasons all docker-compose commands must be executed from root of your project directory.

  Composer: `ibexa/docker` · License: GPL-2.0-only · Shell · Fork of `ibexa/docker`

  </details>

- [ibexa-recipes](https://github.com/se7enxweb/ibexa-recipes) - Repository of the ibexa-recipes project.

  <details><summary>☑️ Officially Approved</summary>

  Twig · Fork of `ibexa/recipes`

  </details>

- [installers](https://github.com/se7enxweb/installers) - A Multi-Framework Composer Library Installer.

  <details><summary>☑️ Officially Approved</summary>

  This is for PHP package authors to require in their composer.json. It will install their package to the correct location based on the specified package type.

  The goal of Installers is to be a simple package type to install path map. Users can also customize the install path per package and package authors can modify the package name upon installing.

  Installers isn't intended on replacing all custom installers. If your package requires special installation handling then by all means, create a custom installer to handle it.

  Composer: `composer/installers` · PHP ^7.2 or ^8.0 · License: MIT · PHP · Fork of `composer/installers`

  </details>

- [launchpad](https://github.com/se7enxweb/launchpad) - CLI tool to bootstrap an eZ Platform project Docker stack / #justcode.

  <details><summary>☑️ Officially Approved</summary>

  eZ Launchpad is a CLI tool to start an eZ Platform project in 5 min on top of a full Docker stack.

  It's brought to you by, and supported by the eZ Community (on ezcommunity.slack.com #ez-launchpad).

  Composer: `ezsystems/launchpad` · PHP ^7.2.5 · PHP · Fork of `ezsystems/launchpad`

  </details>

- [local-development-setup](https://github.com/se7enxweb/local-development-setup) - Netgen's Local Development Setup.

  <details><summary>☑️ Officially Approved</summary>

  This is a guide on setting up modern web development environment with PHP on your local Mac or Linux machine, without using any kind of virtualization.

  PHP · Fork of `netgen/local-development-setup`

  </details>

- [netgen-coding-standard](https://github.com/se7enxweb/netgen-coding-standard) - Coding standard for Netgen packages.

  <details><summary>☑️ Officially Approved</summary>

  This repository provides a default configuration used by all Netgen projects to check for coding standards violations. The config is based on PHP CS Fixer.

  Composer: `netgen/coding-standard` · PHP ^8.3 · License: MIT · PHP · Fork of `netgen/coding-standard`

  </details>

- [netgen-recipes](https://github.com/se7enxweb/netgen-recipes) - Repository.

  <details><summary>☑️ Officially Approved</summary>

  Makefile · Fork of `netgen/recipes`

  </details>

- [netgen-vagrant-ansible-ezplatform](https://github.com/se7enxweb/netgen-vagrant-ansible-ezplatform) - Vagrant & Ansible setup for eZ Platform.

  <details><summary>☑️ Officially Approved</summary>

  Vagrant box, with Ansible provisioning to setup a new eZ Platform project.

  You need to have following installed: - (Vagrant) - (Ansible) - (VirtualBox)

  If you are running Windows (with or without SSD), or Linux/Mac OS X with SSD , copy or symlink Vagrantfile-nfs to Vagrantfile.

  If you are running Linux/Mac OS X without SSD, copy Vagrantfile-reverse-nfs to Vagrantfile.

  Jinja · Fork of `netgen/vagrant-ansible-ezplatform`

  </details>

- [recipes](https://github.com/se7enxweb/recipes) - Symfony Recipes Repository.

  <details><summary>☑️ Officially Approved</summary>

  PHP · Fork of `symfony/recipes`

  </details>

- [rector](https://github.com/se7enxweb/rector) - Ibexa Rector refactoring tool rule sets.

  <details><summary>✅ Officially Supported</summary>

  This package provides a set of Rector rules to allow automatic upgrades between Ibexa DXP versions.

  To use this package, install Ibexa DXP and follow installation instructions below.

  Composer: `se7enxweb/rector` · PHP ≥ 8.5 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/rector`

  </details>

- [sevenx-recipes](https://github.com/se7enxweb/sevenx-recipes) - Repository for use with Exponential Platform DXP.

  <details><summary>✅ Officially Supported</summary>

  PHP

  </details>

- [sevenx_exponential_platform_v5_database_translator](https://github.com/se7enxweb/sevenx_exponential_platform_v5_database_translator) - The solution in one sentence -- Intercept every SQL query just before it hits the wire and every result row just after it comes back from the wire — rewriting legacy names outbound and Ibexa names inbound — so neither ...

  <details><summary>✅ Officially Supported</summary>

  An Exponential extension that makes a fully unmodified Exponential kernel operate transparently on top of an Ibexa DXP 5.0+ database schema — the database whose tables are named ibexa rather than the legacy ez, ezcobj, ezcontentobject prefixes.

  It works by subclassing the three concrete DB handler classes (eZMySQLiDB, eZSQLite3DB, and eZPostgreSQLDB) and intercepting every SQL statement and every result row at the lowest possible layer, rewriting legacy names outbound and Ibexa names inbound, so the ...

  Composer: `se7enxweb/sevenx_exponential_platform_v5_database_translator` · PHP ≥ 8.0.0 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/sevenx_exponential_platform_v5_database_translator)

  </details>

- [site-installer-bundle](https://github.com/se7enxweb/site-installer-bundle) - This bundle installs various Platform Site projects.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/site-installer-bundle` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/site-installer-bundle`

  </details>

## Bundles without a stated line

Bundles whose composer.json names no Platform line, grouped by who wrote them.

### Netgen bundles

Bundles by Netgen: site API, information collection, remote media, enhanced selection, open graph and more.

- [admin-ui-styles](https://github.com/se7enxweb/admin-ui-styles) - Npm package providing base styles for building admin UI interfaces.

  <details><summary>☑️ Officially Approved</summary>

  Styles and js for simple Netgen Admin UI plugins. Including: - jsTree - buttons with effect - tabs - tooltips - resizable sidebar - checkbox enabled/disabled buttons

  If you don't use scss, you can include already built css file from node_modules/@netgen/admin-ui/dist/css/style.css or minified style.min.css.

  If you can't use ES2015 modules and don't need to initialize plugin on specific event, you can include already built js file from node_modules/@netgen/admin-ui/dist/js/include/ngui.js which initializes all of the UI plugins on window load.

  SCSS · Fork of `netgen/admin-ui-styles`

  </details>

- [DebugManGame](https://github.com/se7enxweb/DebugManGame) - Bug hunting game played on Web Summer Camp.

  <details><summary>☑️ Officially Approved</summary>

  An interactive quiz about web development technologies, played by two teams and guiding by the operator.

  The main goal is to catch all the bugs which are hidden under some questions, and to have higher score than the other team.

  Question are located in JSON file and can easily be changed.

  Made with web technologies (JavaScript, HTML, CSS) and external libraries such as Handlebars, jQuery and Bootstrap.

  JavaScript · Fork of `netgen/DebugManGame`

  </details>

- [ezplatform-search-extra](https://github.com/se7enxweb/ezplatform-search-extra) - 7x's extra bits for Exponential Platform search.

  <details><summary>🤝 Official Community Project</summary>

  This only lists all implemented features, see the documentation for more details on specific ones.

  Provides a way to index custom subdocuments to Content document and SubdocumentQuery criterion, available in Content search to define grouped conditions for a custom subdocument.

  Provides a way to sort Content by a subdocument field, choosing score calculation mode and optionally limiting with SubdocumentQuery criterion.

  Note: This will require Solr 6.6 or higher in order to work correctly with all scoring modes.

  Composer: `se7enxweb/ezplatform-search-extra` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `netgen/ezplatform-search-extra`

  </details>

- [ezplatform-site-api](https://github.com/se7enxweb/ezplatform-site-api) - Exponential Platform's Site API is site building productivity layer for Exp/eZ/Ibexa Platform.

  <details><summary>🤝 Official Community Project</summary>

  Netgen's Site API is a productivity layer built for eZ developers, designed to remove the need for boilerplate code and make the development of eZ Platform sites more accessible and less fallible.

  By removing the need to write PHP to solve common problems, Site API enables less technical people and other developers beside PHP ones to do more - such as content creators, project managers and frontend developers.

  Find out more on the documentation site and join #ez-site-api channel on eZ Community Slack (invite).

  Composer: `se7enxweb/ezplatform-site-api` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `netgen/ezplatform-site-api` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-site-api)

  </details>

- [ezplatformsearch](https://github.com/se7enxweb/ezplatformsearch) - EZ Platform Search is an Exponential extension that integrates eZ Platform search capabilities into Exponential.

  <details><summary>🤝 Official Community Project</summary>

  eZ Platform Search is an Exponential extension that integrates eZ Platform search capabilities into Exponential legacy.

  This extension is useful when you wish to run eZ Platform with legacy administration installed and you don't want to maintain two search indexes, one for eZ Platform and one for legacy.

  This extension is aiming to support only legacy search with SearchViewHandling configuration value set to default, thus it will not work if you directly used eZ Find (either in PHP or templates).

  Composer: `se7enxweb/ezplatformsearch` · License: GPL-2.0-only · PHP · Fork of `netgen/ezplatformsearch`

  </details>

- [HtmlPdfApi](https://github.com/se7enxweb/HtmlPdfApi) - An easy way for generating PDF documents from HTML code.

  <details><summary>☑️ Officially Approved</summary>

  Netgen HtmlPdfApi library is a PHP library which exposes HTML PDF API functionalities. HTMLPDFAPI provides an easy way for generating PDF documents from HTML code.

  Composer: `netgen/htmlpdfapi` · License: GPL-2.0-only · PHP · Fork of `netgen/HtmlPdfApi`

  </details>

- [HtmlPdfApiBundle](https://github.com/se7enxweb/HtmlPdfApiBundle) - HTMLPDFAPI provides an easy way for generating PDF documents from HTML code.

  <details><summary>🤝 Official Community Project</summary>

  Netgen HtmlPdfApi Bundle is a bundle which exposes HTML PDF API functionalities through Netgen HtmlPdfApi PHP library. HTMLPDFAPI provides an easy way for generating PDF documents from HTML code.

  Composer: `netgen/htmlpdfapi-bundle` · PHP ^5.6 or ^7.0 · License: GPL-2.0-only · PHP · Fork of `netgen/HtmlPdfApiBundle`

  </details>

- [ibexa-2fa-bundle](https://github.com/se7enxweb/ibexa-2fa-bundle) - This repository is forked from Novactive/NovaeZ2FABundle and upgraded to work with Ibexa 4.x.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Ibexa 2FA Bundle provides two-factor authentication for your ibexa project.

  Add the lib to your composer.json, run composer require netgen/ibexa2fabundle to refresh dependencies.

  Then inject the bundle in the config\bundles.php of your application.

  Composer: `netgen/ibexa-2fa-bundle` · PHP ^8.1 · License: MIT · PHP · Fork of `netgen/ibexa-2fa-bundle`

  </details>

- [ibexa-admin-ui-extra](https://github.com/se7enxweb/ibexa-admin-ui-extra) - Netgen's extra bits for Ibexa CMS Admin UI.

  <details><summary>🤝 Official Community Project</summary>

  Netgen's extra Admin UI bits for Ibexa CMS implements an enhanced administration UI for Ibexa DXP that adds some missing features we loved from Exponential administration interface.

  This package enhances the visibility of Content URLs by Siteaccess. URLs can be viewed in the administration interface under the URL tab within the Content view.

  The extra Admin UI also introduces a Queues module, which provides a dedicated interface for viewing the number of pending messages in each configured Symfony Messenger transport.

  Composer: `se7enxweb/ibexa-admin-ui-extra` · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-admin-ui-extra`

  </details>

- [ibexa-fieldtype-enhanced-link](https://github.com/se7enxweb/ibexa-fieldtype-enhanced-link) - Enhanced link field type for Exponential Platform.

  <details><summary>🤝 Official Community Project</summary>

  Enhanced link field type for Ibexa CMS is a combination of URL and Relation field types with some additional features.

  Composer: `se7enxweb/ibexa-fieldtype-enhanced-link` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-fieldtype-enhanced-link`

  </details>

- [ibexa-forms-bundle](https://github.com/se7enxweb/ibexa-forms-bundle) - Integration of Symfony's Form component with Ibexa Platform Public API.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/ibexa-forms-bundle` · PHP ≥ 8.5 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-forms-bundle`

  </details>

- [ibexa-scheduled-visibility](https://github.com/se7enxweb/ibexa-scheduled-visibility) - Content visibility scheduling for Ibexa CMS.

  <details><summary>🤝 Official Community Project</summary>

  Netgen's Ibexa Scheduled Visibility enables scheduled publishing of content based on publish_from and publish_to fields and further configuration.

  Composer: `se7enxweb/ibexa-scheduled-visibility` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-scheduled-visibility`

  </details>

- [ibexa-search-extra](https://github.com/se7enxweb/ibexa-search-extra) - 7x's extra search bits for Exponential Platform / Ibexa CMS.

  <details><summary>🤝 Official Community Project</summary>

  This only lists all implemented features, see the documentation for more details on specific ones.

  Provides a way to index custom subdocuments to a Content document and SubdocumentQuery criterion, available in Content search to define grouped conditions for a custom subdocument.

  Provides a way to sort Content by a subdocument field, choosing score calculation mode and optionally limiting with SubdocumentQuery criterion.

  Note: This will require Solr 6.6 or higher to work correctly with all scoring modes.

  Composer: `se7enxweb/ibexa-search-extra` · PHP ≥ 7.4 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-search-extra`

  </details>

- [ibexa-site-api](https://github.com/se7enxweb/ibexa-site-api) - Site building productivity layer for the Exponential Platform / Ibexa CMS.

  <details><summary>🤝 Official Community Project</summary>

  Netgen's Site API is a productivity layer built for Ibexa CMS developers, designed to remove the need for boilerplate code and make the development of Ibexa CMS sites more accessible and less fallible.

  By removing the need to write PHP to solve common problems, Site API enables less technical people and other developers beside PHP ones to do more - such as content creators, project managers and frontend developers.

  Find out more on the documentation site and join #ez-site-api channel on eZ Community Slack (invite).

  Composer: `se7enxweb/ibexa-site-api` · PHP ≥ 7.4 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-site-api`

  </details>

- [ibexa-xmltext-fieldtype](https://github.com/se7enxweb/ibexa-xmltext-fieldtype) - XmlText field type for Ibexa OSS.

  <details><summary>🤝 Official Community Project</summary>

  This is the XmlText field type for eZ Platform. It was extracted from the Exponential / Platform 5.x as it has been suceeded by docbook based RichText field type.

  While it does support editing via Platform Admin UI it is only editable as raw xmltext in a textbox, so supported use as of this field type is for temprary upgrde scenarios where legacy admin interface is used, and frontend code is being developed/migrated ...

  Composer: `se7enxweb/ibexa-xmltext-fieldtype` · PHP ^7.4 or ^8.1 · License: GPL-2.0-only · PHP · Fork of `netgen/ibexa-xmltext-fieldtype`

  </details>

- [javascript-cookie-control](https://github.com/se7enxweb/javascript-cookie-control) - JavaScript module for controling cookie consent on your website.

  <details><summary>☑️ Officially Approved</summary>

  JavaScript module for controling cookie consent on your website.

  On every cookie group checkbox change, plugin saves the cookie with that cookie name and accept or revoke value.

  Window opens on every page load until user clicks the #ng-cc-accept button (if the open parameter isn't set to false). After that, the window doesn't open automatically for the duration of the cookie lifetime.

  JavaScript · Fork of `netgen/javascript-cookie-control`

  </details>

- [jquery.ngResponsiveTables](https://github.com/se7enxweb/jquery.ngResponsiveTables) - This jQuery plugin converts regular table view into user friendly table for mobile devices.

  <details><summary>☑️ Officially Approved</summary>

  Preview: ngResponsiveTables - Resize the screen to see how it works

  Warning: This jQuery plugin requires CSS3 in order to work properly!

  HTML · Fork of `netgen/jquery.ngResponsiveTables`

  </details>

- [LiveVotingBundle](https://github.com/se7enxweb/LiveVotingBundle) - Voting application for Web Summer Camp.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/live-voting-bundle` · PHP ≥ 5.3.9 · License: MIT · JavaScript · Fork of `netgen/LiveVotingBundle`

  </details>

- [netgen-git-hooks](https://github.com/se7enxweb/netgen-git-hooks) - Various Git hooks used by Netgen websites.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/git-hooks` · PHP ^8.1 · License: MIT · PHP · Fork of `netgen/git-hooks`

  </details>

- [netgen-toolbar](https://github.com/se7enxweb/netgen-toolbar) - For additional custom adjustments, a CSS variable --ngtoolbar-height is provided and can be used throughout your project's CSS as needed.

  <details><summary>🤝 Official Community Project</summary>

  Each component or block item that is supposed to be editable needs to have 2 data parameters with content ID and location ID and one unique data parameter that indicates if it's a component or a block item.

  The toolbar is displayed only to authenticated users who have the ngtoolbar/use Ibexa policy, ensuring that only authorized users can access toolbar functionalities.

  Composer: `se7enxweb/toolbar` · PHP ^8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/toolbar`

  </details>

- [NetgenAdminUISyliusBundle](https://github.com/se7enxweb/NetgenAdminUISyliusBundle) - This bundle integrates Sylius into Netgen Admin UI.

  <details><summary>🤝 Official Community Project</summary>

  This bundle integrates Sylius into Netgen Admin UI by adding a menu plugin which loads the complete Sylius admin interface inside the Netgen Admin UI itself.

  Composer: `netgen/admin-ui-sylius-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenAdminUISyliusBundle`

  </details>

- [NetgenBirthdayBundle](https://github.com/se7enxweb/NetgenBirthdayBundle) - This bundle provides an Exponential / eZ Platform field type that stores the date in the format of YYYY-MM-DD in the attribute data_text field.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Birthday Bundle is an Ibexa Platform bundle that provides an implementation of ezbirthday field type.

  Composer: `se7enxweb/birthday-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenBirthdayBundle`

  </details>

- [NetgenContentTypeListBundle](https://github.com/se7enxweb/NetgenContentTypeListBundle) - Netgen Content Type List Bundle is an Exponential and eZ Platform bundle that provides a field type to select and store a list of content type identifiers.

  <details><summary>🤝 Official Community Project</summary>

  Netgen ContentType List Bundle is an Ibexa Platform bundle that provides a field type to select and store a list of content type identifiers.

  Composer: `se7enxweb/content-type-list-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenContentTypeListBundle`

  </details>

- [NetgenEnhancedBinaryFileBundle](https://github.com/se7enxweb/NetgenEnhancedBinaryFileBundle) - Netgen Enhanced Binary FIle Bundle is an eZ Platform bundle that provides a field type that reimplements ezbinaryfile field type.

  <details><summary>🤝 Official Community Project</summary>

  NetgenEnhancedBinaryFileBundle is an Exponential 5/Platform bundle that provides a field type that reimplements ezbinaryfile field type.

  This repository represents Exponential 5 rewrite of the original Exponential 4 extension called enhancedezbinaryfile.

  However, The Exponential 4 extension is still required to populate field type through the admin interface.

  When you install this bundle with Composer, the Exponential 4 extension is installed automatically but not activated in settings.

  Composer: `netgen/enhanced-binary-file-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenEnhancedBinaryFileBundle`

  </details>

- [NetgenEnhancedSelectionBundle](https://github.com/se7enxweb/NetgenEnhancedSelectionBundle) - Enhanced Selection Bundle is an Exponential Platform bundle that provides a field type that reimplements ezselection field type.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Enhanced Selection Bundle is an Ibexa Platform bundle that provides a field type that allows defining and storing selection options with identifiers instead of using numerical indexes like ezselection field type built into Ibexa kernel does.

  Advantage is the ability to move the options up and down in the field definition without affecting the semantics of the values stored in the fields.

  Composer: `se7enxweb/enhanced-selection-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenEnhancedSelectionBundle`

  </details>

- [NetgenHybridApproachBundle](https://github.com/se7enxweb/NetgenHybridApproachBundle) - Exponential Summer Camp 2014 workshop repo.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/hybridapproachbundle` · License: GPL-2.0 · PHP · Fork of `netgen/HybridApproachBundle`

  </details>

- [NetgenInformationCollectionBundle](https://github.com/se7enxweb/NetgenInformationCollectionBundle) - Information collection alike feature for Exponential Platform.

  <details><summary>🤝 Official Community Project</summary>

  The information collection feature makes it possible to gather user input when a node referencing an information collector object is viewed. It is typically useful when it comes to the creation of feedback forms, polls, etc.

  An object can collect information if at least one of the class attributes is marked as an information collector. When the object is viewed, each collector attribute will be displayed using the chosen datatype's data collector template.

  This bundle reimplements information collection feature in Ibexa Platform stack.

  Composer: `se7enxweb/information-collection-bundle` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenInformationCollectionBundle` · [Packagist](https://packagist.org/packages/se7enxweb/information-collection-bundle)

  </details>

- [NetgenOpenGraphBundle](https://github.com/se7enxweb/NetgenOpenGraphBundle) - Netgen Open Graph Bundle is an Exponential and eZ Platform bundle that allows simple integration with Open Graph protocol.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Open Graph Bundle is an Ibexa Platform bundle that provides simple integration with Open Graph protocol. It uses Content object which is currently displayed to generate Open Graph meta tags, according to configuration.

  Composer: `se7enxweb/open-graph-bundle` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenOpenGraphBundle`

  </details>

- [NetgenRemoteMediaBundle](https://github.com/se7enxweb/NetgenRemoteMediaBundle) - Netgen Remote Media Bundle is an eZ Platform and Exponential extension providing field type which supports remote resource providers such as Cloudinary.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Remote Media Bundle is a bundle providing support for remote resource providers, primarily Cloudinary.

  This repository contains an API for remote resource providers and currently an implementation for Cloudinary (a wrapper above Cloudinary PHP library). It also contains a Vue.js app for managing resources.

  Composer: `se7enxweb/remote-media-bundle` · PHP ^8.3 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenRemoteMediaBundle`

  </details>

- [NetgenRichTextDataTypeBundle](https://github.com/se7enxweb/NetgenRichTextDataTypeBundle) - 7x Netgen RichText datatype bundle allows Exponential to work with rich text (ezrichtext) field type available in eZ Platform.

  <details><summary>🤝 Official Community Project</summary>

  This bundle implements legacy Exponential datatype counterpart of rich text field type (ezrichtext) from eZ Platform.

  The point of the datatype is to enable Exponential to edit and publish content which has a rich text field.

  As it is not possible to use Alloy Editor outside of eZ Platform UI, this bundle only shows the raw XML content of the field in a text area.

  It is, however, possible to manually change the data in the text area and it will be persisted (together with relations and links to embedded content).

  Composer: `se7enxweb/richtext-datatype-bundle` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenRichTextDataTypeBundle` · [Packagist](https://packagist.org/packages/se7enxweb/richtext-datatype-bundle)

  </details>

- [netgensearchandfilterbundle](https://github.com/se7enxweb/netgensearchandfilterbundle) - Netgen Search And Filter Bundle is an Exponential 5 solution for configuring pages with custom searching and filtering.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `netgen/searchandfilter-bundle` · License: GPL-2.0 · PHP · Fork of `netgen/netgensearchandfilterbundle`

  </details>

- [NetgenSiteAccessRoutesBundle](https://github.com/se7enxweb/NetgenSiteAccessRoutesBundle) - Netgen Siteaccess Routes Bundle is an Exponential / eZ Platform bundle which allows you to specify in which siteaccesses or siteaccess groups can a route be used.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Siteaccess Routes Bundle is an Ibexa Platform bundle which allows you to specify in which siteaccesses or siteaccess groups can a route be used.

  As a special case, you can use default keyword to signal that the route is also accessible in the default siteaccess, whichever siteaccess that may be.

  If the route is not available in current siteaccess, a 404 Not Found response will be returned.

  Composer: `se7enxweb/siteaccess-routes-bundle` · License: GPL-2.0-only · PHP · Fork of `netgen/NetgenSiteAccessRoutesBundle`

  </details>

- [ngsymfonytools-bundle](https://github.com/se7enxweb/ngsymfonytools-bundle) - Integration of netgen/ngsymfonytools as a Legacy Bundle.

  <details><summary>🤝 Official Community Project</summary>

  ngsymfonytools-bundle integrates the legacy netgen/ngsymfonytools as a Legacy bundle, a feature introduced in Exponential 5.3 see

  Installing this bundle will automatically install (via composer) the legacy extension, and enable it transparently.

  It shouldn't be required to install it, since it is required by ezsystems/comments-bundle, and installed by default.

  If need be, run composer require ezsystems/ngsymfonytools-bundle: to your Exponential 5 app's composer.json, and run composer install.

  Composer: `ezsystems/ngsymfonytools-bundle` · License: GPL-2.0 · PHP · Fork of `ezsystems/ngsymfonytools-bundle`

  </details>

- [openapi](https://github.com/se7enxweb/openapi) - Netgen's OpenAPI implementation.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/openapi` · PHP ^8.2 · License: GPL-2.0-only · PHP · Fork of `netgen/openapi`

  </details>

- [openapi-ibexa](https://github.com/se7enxweb/openapi-ibexa) - OpenAPI implementation for Ibexa CMS.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `netgen/openapi-ibexa` · PHP ^8.2 · License: GPL-2.0-only · PHP · Fork of `netgen/openapi-ibexa`

  </details>

- [remote-media-ibexa](https://github.com/se7enxweb/remote-media-ibexa) - Netgen Remote Media & Ibexa DXP integration.

  <details><summary>🤝 Official Community Project</summary>

  This bundle provides an integration of Netgen Remote Media for Ibexa CMS 4.6 and 5.0.

  Running tests requires that you have complete vendors installed, so run composer install before running the tests.

  Composer: `netgen/remote-media-ibexa` · PHP ^8.3 · License: GPL-2.0-only · PHP · Fork of `netgen/remote-media-ibexa`

  </details>

- [site-bundle](https://github.com/se7enxweb/site-bundle) - 7x Site Bundle is an Exponential Platform bundle that implements common features that are used by 7x Suite to implement websites.

  <details><summary>🤝 Official Community Project</summary>

  Netgen Site Bundle is an eZ Platform bundle that implements common features that are used by Netgen to implement websites.

  nguser_setting holds which users have activated their account. The bundle writes to it whenever an enabled user is created. Every install type of the Platform creates it.

  This package is not intended to be used standalone, but is instead designed to be used as a base bundle for Netgen sites based on eZ Platform, like Netgen Media Site.

  Composer: `se7enxweb/site-bundle` · PHP ^7.4 or ^8.0 · License: GPL-2.0-or-later · PHP · Fork of `netgen/site-bundle` · [Packagist](https://packagist.org/packages/se7enxweb/site-bundle)

  </details>

- [site-generator-bundle](https://github.com/se7enxweb/site-generator-bundle) - This bundle generates a Exponential Platform Site project.

  <details><summary>✅ Officially Supported</summary>

  This bundle generates a client project from an existing Netgen Site project with an interactive and intuitive command.

  Composer: `se7enxweb/site-generator-bundle` · PHP ^7.4 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `netgen/site-generator-bundle`

  </details>

- [SyliusAkeneoPlugin](https://github.com/se7enxweb/SyliusAkeneoPlugin) - This Sylius plugin allows you to import data from Akeneo PIM.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `synolia/sylius-akeneo-plugin` · PHP ^8.0 · License: EUPL-1.2 · PHP · Fork of `netgen/SyliusAkeneoPlugin`

  </details>

- [TagsBundle](https://github.com/se7enxweb/TagsBundle) - Exponential Platform Tags Bundle is a Platform bundle for taxonomy management and easier classification of content, providing more functionality for tagging content than ezkeyword field type included in eZ Platform ...

  <details><summary>🤝 Official Community Project</summary>

  Netgen Tags Bundle is an Ibexa DXP bundle for taxonomy management and easier classification of content, providing more functionality for tagging content than ibexa_keyword field type included in Ibexa core.

  Release 3.0 of this bundle was backed in crowdfunding campaign by Netmaking AS, Greater Stavanger and others.

  There are two sets of tests available, unit tests and legacy integration tests.

  Composer: `se7enxweb/tagsbundle` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `netgen/TagsBundle`

  </details>

- [WscLiveVoting](https://github.com/se7enxweb/WscLiveVoting) - Voting application for Web Summer Camp.

  <details><summary>☑️ Officially Approved</summary>

  Git clone cd LiveVoting mkdir src cd src mkdir Netgen cd Netgen Git clone cd ../../ # move to production mode composer install --no-dev --optimize-autoloader PHP app/console cache:clear --env=prod --no-debug PHP app/console assetic:dump --env=prod --no-debug

  Composer: `symfony/framework-standard-edition` · PHP ≥ 5.3.3 · License: MIT · PHP · Fork of `netgen/LiveVoting`

  </details>

### Ibexa and eZ Systems bundles

Bundles and components by Ibexa and eZ Systems: the admin UI, REST, GraphQL, rich text, search, HTTP cache, design engine and the other parts of the Platform.

- [.github](https://github.com/se7enxweb/.github) - Default community health files.

  <details><summary>☑️ Officially Approved</summary>

  This repository contains the default community health files for all se7enxweb repositories hosting Exponential Platform and related open-source projects.

  These files apply automatically to every repository in the se7enxweb organisation that does not have its own copy.

  Exponential Platform is a professional PHP application framework with advanced CMS functionality, driven by 7x — the North American corporation leading the continued development, support, hosting, and community growth of the platform.

  Fork of `ezsystems/.github`

  </details>

- [admin-ui-assets](https://github.com/se7enxweb/admin-ui-assets) - Options: 1. -v : tag to be released 1. -b : branch used to create the tag.

  <details><summary>✅ Officially Supported</summary>

  If you are tagging for eZPlatform 2.5.x LTS you should use the 4.x branch.

  Composer: `se7enxweb/admin-ui-assets` · PHP ≥ 8.4 · License: GPL-2.0-or-later · Shell · Fork of `ibexa/admin-ui-assets` · [Packagist](https://packagist.org/packages/se7enxweb/admin-ui-assets)

  </details>

- [behat](https://github.com/se7enxweb/behat) - Ibexa BehatBundle makes development of Behat tests for Ibexa DXP quicker and easier.

  <details><summary>✅ Officially Supported</summary>

  For more information about BehatBundle, see: - Getting started - Running tests - Available features - Extending BehatBundle

  Composer: `se7enxweb/behat` · PHP ≥ 8.5 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/behat`

  </details>

- [behat-screenshot-image-driver-cloudinary](https://github.com/se7enxweb/behat-screenshot-image-driver-cloudinary) - This package is an image driver for the bex/behat-screenshot behat extension which can upload the screenshot to Cloudinary and print the url of the uploaded image.

  <details><summary>✅ Officially Supported</summary>

  You can choose how to upload files: - signed upload: export the Cloudinary values (cloud name, API Key and API Secret) as environmental variables - unsigned upload: set the cloud_name and preset in configuration

  Other options: - limit: specifies the number of screenshots that can be taken in a single Behat run. It's based on number of files in screenshot_directory, so make sure that the folder is empty before the tests are run and cleaned only after the whole suite ...

  Composer: `se7enxweb/behat-screenshot-image-driver-cloudinary` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/behat-screenshot-image-driver-cloudinary`

  </details>

- [BehatBundle](https://github.com/se7enxweb/BehatBundle) - Bundle for common reusable sentance implementations & other common needs for Behat testing in Exponential Platform bundles/projects.

  <details><summary>✅ Officially Supported</summary>

  Ibexa BehatBundle makes development of Behat tests for Ibexa DXP quicker and easier.

  For more information about BehatBundle, see: - Getting started - Running tests - Available features - Extending BehatBundle

  Composer: `se7enxweb/behatbundle` · PHP ^7.3 or ^8.0 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/BehatBundle`

  </details>

- [bundle-generator](https://github.com/se7enxweb/bundle-generator) - Symfony Bundle generator for Ibexa DXP based projects.

  <details><summary>☑️ Officially Approved</summary>

  This creates a bundle files structure in the ./target directory.

  Composer: `ibexa/bundle-generator` · PHP ≥ 8.3 · License: (GPL-2.0-only or proprietary) · PHP · Fork of `ibexa/bundle-generator`

  </details>

- [compatibility-layer](https://github.com/se7enxweb/compatibility-layer) - Repository of the compatibility-layer project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `ibexa/compatibility-layer` · PHP ^7.4 or ^8.0 · PHP · Fork of `ibexa/compatibility-layer`

  </details>

- [content-forms](https://github.com/se7enxweb/content-forms) - This package provides form-based integration for the Symfony Forms into Content and User objects in Kernel.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/content-forms` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/content-forms`

  </details>

- [core](https://github.com/se7enxweb/core) - Exponential Platform DXP Core (v4/v5/v6).

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/exponential-platform-dxp-core` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/core` · [Packagist](https://packagist.org/packages/se7enxweb/exponential-platform-dxp-core)

  </details>

- [core-persistence](https://github.com/se7enxweb/core-persistence) - Repository of the core-persistence project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/core-persistence` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/core-persistence`

  </details>

- [core-search](https://github.com/se7enxweb/core-search) - Repository of the core-search project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/core-search` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/core-search`

  </details>

- [cron](https://github.com/se7enxweb/cron) - This package exposes dragonmantank/cron-expression package for use in Ibexa (or just plain Symfony) via a simle command ibexa:cron:run.

  <details><summary>✅ Officially Supported</summary>

  This is not a replacement for cron/cron-bundle but rather a simpler alternative to it which can more easily grow into focusing more on Ibexa Platform needs in the future including e.g.

  Setting up own cron jobs is as simple as tagging services for your existing Symfony Commands.

  The tag takes the following arguments: - name: ibexa.cron.job - schedule: Takes any kind of format supported by dragonmantank/cron-expression, which mimics Linux crontab format. E.g.

  Composer: `se7enxweb/cron` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/cron`

  </details>

- [design-engine](https://github.com/se7enxweb/design-engine) - This package allows to define fallback order for templates and assets.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/design-engine` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/design-engine`

  </details>

- [design-system](https://github.com/se7enxweb/design-system) - Main repository for Design System - Assets, React Components and Storybook.

  <details><summary>☑️ Officially Approved</summary>

  This command replaces design system directories from admin-ui-assets with symlinks to this repository. It also updates ibexa.tsconfig.json file with aliases to this repository.

  By default Storybook tests if there's running instance on In order to change it, create file .env.local in main storybook directory.

  Options: 1. -v : tag to be released 1. -b : branch used to create the tag

  TypeScript · Fork of `ibexa/design-system`

  </details>

- [design-system-twig](https://github.com/se7enxweb/design-system-twig) - Repository for Design System components made in twig for Symfony.

  <details><summary>✅ Officially Supported</summary>

  The controls of the Exponential Platform administration interface as Twig components: buttons, fields, dropdowns, tabs, alerts and more, with the browser scripts that belong to them.

  This package has no style sheet and no icons. Both come with the assets of the administration interface, and so does Popper, which places the lists of the dropdowns.

  It needs TwigBundle, TwigComponentBundle, WebpackEncoreBundle and the design engine of the platform.

  Composer: `se7enxweb/design-system-twig` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/design-system-twig`

  </details>

- [diff](https://github.com/se7enxweb/diff) - Implementation for PHP, factored out of PHPUnit into a stand-alone component.

  <details><summary>☑️ Officially Approved</summary>

  Diff implementation for PHP, factored out of PHPUnit into a stand-alone component.

  This is default builder, which generates the output close to udiff and is used by PHPUnit.

  Generates (strict) Unified diff's (unidiffs) with hunks, similar to diff -u and compatible with patch and Git apply.

  You can pass any output builder to the Differ class as longs as it implements the DiffOutputBuilderInterface.

  Composer: `ezsystems/diff` · PHP ^7.4 or ^8.0 · License: BSD-3-Clause · PHP · Fork of `ibexa/diff`

  </details>

- [doctrine-dbal-schema](https://github.com/se7enxweb/doctrine-dbal-schema) - This Symfony Bundle provides basic abstraction layer for cross-DBMS schema import.

  <details><summary>✅ Officially Supported</summary>

  It introduces custom Yaml format for schema definition and provides autowired APIs.

  Provided by APIs defined on the \EzSystems\DoctrineSchema\API\SchemaImporter interface, imports given Yaml source string or Yaml file into \Doctrine\DBAL\Schema object.

  Provided by APIs defined on the \EzSystems\DoctrineSchema\API\SchemaExporter interface, exports given \Doctrine\DBAL\Schema object to the custom Yaml format.

  Composer: `se7enxweb/doctrine-dbal-schema` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/doctrine-dbal-schema`

  </details>

- [doctrine-migrations](https://github.com/se7enxweb/doctrine-migrations) - Exponential Platform packages change their database tables from release to release. This Symfony bundle runs those changes.

  <details><summary>✅ Officially Supported</summary>

  Exponential Platform packages change their database tables from release to release. This Symfony bundle runs those changes. Every change is a PHP class written for Doctrine Migrations, and a package registers it as a tagged service.

  SQLite, MySQL, MariaDB and PostgreSQL are supported. Oracle (12.2 or newer) and SQL Server are prepared, but not yet tested with a real database.

  Register the bundle next to Doctrine's own migrations bundle, which it needs. The order does not matter.

  Composer: `se7enxweb/doctrine-migrations` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/doctrine-migrations`

  </details>

- [doctrine-schema](https://github.com/se7enxweb/doctrine-schema) - This Symfony Bundle provides basic abstraction layer for cross-DBMS schema import.

  <details><summary>✅ Officially Supported</summary>

  It introduces custom Yaml format for schema definition and provides autowired APIs.

  Provided by APIs defined on the \Ibexa\Contracts\DoctrineSchema\SchemaImporterInterface interface, imports given Yaml source string or Yaml file into \Doctrine\DBAL\Schema object.

  Provided by APIs defined on the \Ibexa\Contracts\DoctrineSchema\SchemaExporterInterface interface, exports given \Doctrine\DBAL\Schema object to the custom Yaml format.

  Composer: `se7enxweb/doctrine-schema` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/doctrine-schema`

  </details>

- [ez-amp-bundle](https://github.com/se7enxweb/ez-amp-bundle) - EZ Platform Bundle that provides Accelerated Mobile Pages (AMP) Support.

  <details><summary>🤝 Official Community Project</summary>

  Accelerated Mobile Pages is an initiative from Google to speed up mobile browsing. AMP is an open standard based on HTML. It enforces performance by limiting functionality and includes remote caching from Google to allow quick embedded views to search results.

  Given Google's continuing dominance search both publishers and CMS vendors need to take AMP into account. This bundle enables eZ Platform installations to have quick access to an AMP formatted version of content objects.

  Composer: `janit/ez-amp-bundle` · License: MIT · Twig · Fork of `crevillo/ez-amp-bundle`

  </details>

- [ez-react-todo](https://github.com/se7enxweb/ez-react-todo) - EZ Platform JS CAPI React.js demo.

  <details><summary>☑️ Officially Approved</summary>

  A simple todo application built with React.js that uses the eZ Platform JavaScript Client API library for persisting state to the eZ Platform content repository.

  JavaScript · Fork of `janit/ez-react-todo`

  </details>

- [ez-support-tools](https://github.com/se7enxweb/ez-support-tools) - Bundle, provides functionality for system information and in the future tools for identifying issues.

  <details><summary>✅ Officially Supported</summary>

  This bundle provides information about the system eZ Platform/Studio is running on, intended to help system administrators and Support engineers.

  Composer: `se7enxweb/ez-support-tools` · PHP ^7.1 or ^8.0 · License: GPL-2.0 · PHP · Fork of `ezsystems/ez-support-tools`

  </details>

- [ezplatform-admin-ui](https://github.com/se7enxweb/ezplatform-admin-ui) - Repository dedicated to the Exponmential Platform Admin UI Bundle, Admin UI for eZ Platform v2+.

  <details><summary>✅ Officially Supported</summary>

  This repository is dedicated to the Ibexa Admin UI Bundle, which contains all the necessary parts to run the Ibexa DXP Back Office interface.

  This package is part of Ibexa DXP. To use this package, install Ibexa DXP.

  Composer: `se7enxweb/ezplatform-admin-ui` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-admin-ui`

  </details>

- [ezplatform-admin-ui-assets](https://github.com/se7enxweb/ezplatform-admin-ui-assets) - Options: 1. -v : tag that will be released 1. -b : branch which will be used to create the tag.

  <details><summary>✅ Officially Supported</summary>

  If you are tagging for eZPlatform 2.5.x LTS you should use the 4.x branch.

  Composer: `se7enxweb/ezplatform-admin-ui-assets` · License: GPL-2.0 · Shell · Fork of `ezsystems/ezplatform-admin-ui-assets`

  </details>

- [ezplatform-admin-ui-modules](https://github.com/se7enxweb/ezplatform-admin-ui-modules) - Repository dedicated to re-useable React JS components for eZ Platform Admin UI.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-admin-ui-modules` · License: GPL-2.0-only · JavaScript · Fork of `ezsystems/ezplatform-admin-ui-modules`

  </details>

- [ezplatform-alloyeditor-element-width](https://github.com/se7enxweb/ezplatform-alloyeditor-element-width) - 7x Exponential Platform bundle: UI to edit element width in Online Editor — se7enxweb fork with se7enxweb/* dependency fixes.

  <details><summary>🤝 Official Community Project</summary>

  This bundle allows editing the width style for any HTML elements in eZ Platform Online Editor.

  Composer: `se7enxweb/ezplatform-alloyeditor-element-width` · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-alloyeditor-element-width)

  </details>

- [ezplatform-captcha](https://github.com/se7enxweb/ezplatform-captcha) - One of the request me and my teammates at The Cocktail receive in the last times is to have a captcha mechanism in the admin login form and also in the recover password form.

  <details><summary>🤝 Official Community Project</summary>

  This bundle allows this possibility taking advantage of the gregwar/captcha-bundle and gregwar-captcha packages.

  To add captcha to those forms, it works different depending on the form

  in eZ Platform, login form is not a Symfony Form. Instead, is a normal form that you can see in the login.html.twig template.

  Composer: `crevillo/ezplatform-captcha` · PHP ^7.1 · License: GPL-2.0-only · PHP · Fork of `crevillo/ezplatform-captcha`

  </details>

- [ezplatform-content-forms](https://github.com/se7enxweb/ezplatform-content-forms) - This package provides form-based integration for the Symfony Forms into Content and User objects in Kernel.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-content-forms` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 or ^8.5 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-content-forms`

  </details>

- [ezplatform-core](https://github.com/se7enxweb/ezplatform-core) - Repository dedicated to the eZ Platform Core Bundles & Components.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-core` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-core`

  </details>

- [ezplatform-cron](https://github.com/se7enxweb/ezplatform-cron) - This package exposes cron/cron package for use in eZ Platform (or just plain Symfony) via a simle command ezplatform:cron:run.

  <details><summary>🤝 Official Community Project</summary>

  This is not a replacement for cron/cron-bundle but rather a simpler alternative to it which can more esaily grow into focusing more on eZ Platform needs in the future including e.g.

  Setting up own cron jobs is as simple as tagging services for your existing Symfony Commands.

  The tag takes the following arguments: - name: ezplatform.cron.job - schedule: Takes any kind of format supported by cron/cron, which mimics Linux crontab format. E.g.

  Composer: `se7enxweb/ezplatform-cron` · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-cron` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-cron)

  </details>

- [ezplatform-design-engine](https://github.com/se7enxweb/ezplatform-design-engine) - Design fallback system for eZ Platform similar to legacy design fallback system. Lets you define fallback order for templates and assets.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-design-engine` · License: MIT · PHP · Fork of `ezsystems/ezplatform-design-engine` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-design-engine)

  </details>

- [ezplatform-graphql](https://github.com/se7enxweb/ezplatform-graphql) - GraphQL server for Exponential Platform, the open source 7x Synergy / Symfony CMS.

  <details><summary>✅ Officially Supported</summary>

  This Symfony bundle adds a GraphQL server to eZ Platform, the Open Source CMS.

  It first and foremost exposes the domain modelled using the repository, based on content types groups, content types and fields definitions. Use it to implement apps or sites dedicated to a given repository structure.

  Warning: this feature requires specific setup steps. See the Domain Schema documentation.

  Composer: `se7enxweb/ezplatform-graphql` · License: MIT · PHP · Fork of `ezsystems/ezplatform-graphql`

  </details>

- [ezplatform-http-cache](https://github.com/se7enxweb/ezplatform-http-cache) - HTTP cache handling for eZ Platform, using multi tagging (incl Varnish xkey).

  <details><summary>✅ Officially Supported</summary>

  Provides HTTP cache handling for eZ Platform, by default since version 1.12. From ezpublish-kernel, it adds support for mult-tagging for Symfony Proxy, Varnish (using xkey). Support for Fastly is part of the eZ Platform Cloud Enterprise offer as of 1.13 LTS.

  For usage with Varnish see the dedicated document in docs/varnish

  As of v0.7, if you have several repositories configured, the tags will be prefixed by repository name on non default repository. E.g. "intranet_path-1".

  Composer: `se7enxweb/ezplatform-http-cache` · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-http-cache`

  </details>

- [ezplatform-matrix-fieldtype](https://github.com/se7enxweb/ezplatform-matrix-fieldtype) - Repository dedicated to Matrix Field Type for eZ Platform, it replaces previous version found on ezcommunity/EzMatrixFieldTypeBundle.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/ezplatform-matrix-fieldtype` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `brookinsconsulting/ezplatform-matrix-fieldtype` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-matrix-fieldtype)

  </details>

- [ezplatform-query-fieldtype](https://github.com/se7enxweb/ezplatform-query-fieldtype) - EZ Platform field type that lists content items based by querying the repository.

  <details><summary>🤝 Official Community Project</summary>

  This Field Type allows the content manager to map an executable Repository Query to a Field.

  Composer: `se7enxweb/ezplatform-query-fieldtype` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-query-fieldtype` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-query-fieldtype)

  </details>

- [ezplatform-richtext](https://github.com/se7enxweb/ezplatform-richtext) - Exponential Platform Rich Text Field Type Bundle.

  <details><summary>✅ Officially Supported</summary>

  This Bundle provides RichText (ezrichtext) Field Type for eZ Platform 2.4 and higher. It is a Field Type for supporting rich formatted text stored in a structured XML format.

  This package overrides services provided by the eZ\Publish\Core\FieldType\RichText namespace of ezsystems/ezpublish-kernel package.

  This Field Type succeeds the former XMLText Field Type found in Exponential 5.x and before.

  Composer: `se7enxweb/ezplatform-richtext` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-richtext`

  </details>

- [ezplatform-search](https://github.com/se7enxweb/ezplatform-search) - See the official documentation to learn more about features of Ibexa DXP and Ibexa Open Source.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-search` · PHP ^7.3 or ^8.0 or ^8.1 or ^8.2 or ^8.3 or ^8.4 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/ezplatform-search`

  </details>

- [ezplatform-solr-search-engine](https://github.com/se7enxweb/ezplatform-solr-search-engine) - Solr powered search handler for Exponential Platform.

  <details><summary>✅ Officially Supported</summary>

  Solr Search Engine Bundle for use with: - v1.6+: eZ Platform 2.5LTS+ bundled out of the box with Solr 6.x recommended: 6.6 which is an LTS - v1.5: eZ Platform 1.7LTS & 1.13LTS bundled out of the box with Solr 6.x or 4.10.4 recommended: 6.6 which is an ...

  Usage of Criterion and SortClause for Fields does not perform well on medium to larger amount of data with Legacy Search Engine (SQL), use Solr for this.

  Composer: `se7enxweb/ezplatform-solr-search-engine` · PHP ^7.1 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-solr-search-engine`

  </details>

- [ezplatform-standard-design](https://github.com/se7enxweb/ezplatform-standard-design) - This Bundle defines standard Design and Theme to be handled by ezplatform-design-engine.

  <details><summary>✅ Officially Supported</summary>

  Standard Design is the default Design used by the templates shipped with eZ Platform.

  Composer: `se7enxweb/ezplatform-standard-design` · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-standard-design`

  </details>

- [ezplatform-tinymce-html-fieldtype](https://github.com/se7enxweb/ezplatform-tinymce-html-fieldtype) - EZ Platform TinyMCE HTML Editor for content datatype. Great for flexible developers!

  <details><summary>🤝 Official Community Project</summary>

  This package provides a way to enter html directly in eZ with the help of TinyMCE Editor.

  The idea come from some request of our customers, asking us for this possibility.

  While we try to explain that is not the best idea (security issues may come, also if you enter html badly look and feel may be corrupted...), we are here in a clear case of "custom want this". Period.

  Composer: `crevillo/ezplatform-tinymce-html-fieldtype` · License: GPL-2.0-only · PHP · Fork of `brookinsconsulting/ezplatform-tinymce-html-fieldtype`

  </details>

- [ezplatform-user](https://github.com/se7enxweb/ezplatform-user) - Repository dedicated to eZ Platform User management.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/ezplatform-user` · PHP ^7.4 or ^8.0 · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-user`

  </details>

- [ezplatform-xmltext-fieldtype](https://github.com/se7enxweb/ezplatform-xmltext-fieldtype) - XmlText field type for Platform.

  <details><summary>🤝 Official Community Project</summary>

  This is the XmlText field type for eZ Platform. It was extracted from the Exponential / Platform 5.x as it has been suceeded by docbook based RichText field type.

  Note: This Field Type supports editing via Platform UI v1, however only as raw (simplified) xml. There has currently not been any attempts at getting Online Editor from legacy extension to work with within Platform UI, to do that among other things someone ...

  Composer: `se7enxweb/ezplatform-xmltext-fieldtype` · License: GPL-2.0-only · PHP · Fork of `ezsystems/ezplatform-xmltext-fieldtype` · [Packagist](https://packagist.org/packages/se7enxweb/ezplatform-xmltext-fieldtype)

  </details>

- [EzSystemsPrivacyCookieBundle](https://github.com/se7enxweb/EzSystemsPrivacyCookieBundle) - This bundle adds privacy cookie banner into Symfony applications.

  <details><summary>🤝 Official Community Project</summary>

  $bundles = array( // ... // starting from Symfony 2.8 you have to enable AsseticBundle manually if you haven't done it before new Symfony\Bundle\AsseticBundle\AsseticBundle() );

  Insert the following {{ show_privacy_cookie_banner(%privacy_policy_url%) }} helper somewhere in your footer template before the body ending tag. Replace the %privacy_policy_url% parameter with your policy page address.

  Note that the %privacy_policy_url% parameter is not required, in this case no policy link will be shown.

  Composer: `ezsystems/privacy-cookie-bundle` · License: GPL-2.0 · PHP · Fork of `ezsystems/EzSystemsPrivacyCookieBundle`

  </details>

- [fieldtype-matrix](https://github.com/se7enxweb/fieldtype-matrix) - Repository dedicated to Matrix Field Type for Ibexa DXP and Ibexa Open Source.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `se7enxweb/fieldtype-matrix` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/fieldtype-matrix`

  </details>

- [fieldtype-query](https://github.com/se7enxweb/fieldtype-query) - This Field Type allows the content manager to map an executable Repository Query to a Field.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/fieldtype-query` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/fieldtype-query`

  </details>

- [fieldtype-richtext](https://github.com/se7enxweb/fieldtype-richtext) - This package contains the RichText (ibexa_richtext) Field Type for Exponential Platform DXP. It is a Field Type for supporting rich formatted text stored in a structured XML format.

  <details><summary>✅ Officially Supported</summary>

  This package contains the RichText (ibexa_richtext) Field Type for Ibexa DXP. It is a Field Type for supporting rich formatted text stored in a structured XML format.

  Composer: `se7enxweb/fieldtype-richtext` · PHP ≥ 8.4 · License: GPL-2.0-only · PHP · Fork of `ibexa/fieldtype-richtext` · [Packagist](https://packagist.org/packages/se7enxweb/fieldtype-richtext)

  </details>

- [graphql](https://github.com/se7enxweb/graphql) - This package contains a GraphQL server implementation for Ibexa DXP and Ibexa Open Source.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/graphql` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/graphql`

  </details>

- [graphql-php](https://github.com/se7enxweb/graphql-php) - A PHP port of GraphQL reference implementation.

  <details><summary>✅ Officially Supported</summary>

  This is a PHP implementation of the GraphQL specification based on the reference implementation in JavaScript.

  If you don't know what GraphQL is, visit this official website by the Facebook engineering team.

  This project exists thanks to all the people who contribute. (Contribute).

  Support this project by becoming a sponsor. Your logo will show up here with a link to your website. (Become a sponsor)

  Composer: `se7enxweb/graphql-php` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `ibexa/graphql-php`

  </details>

- [http-cache](https://github.com/se7enxweb/http-cache) - This package contains the advanced caching features to provide HTTP cache handling for Ibexa DXP.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/http-cache` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/http-cache`

  </details>

- [i18n](https://github.com/se7enxweb/i18n) - This is a meta repository that centralizes Ibexa translations to ease synchronization with Crowdin.

  <details><summary>✅ Officially Supported</summary>

  This repository is supposed to be used on a production project. There is an integration configured between Crowdin and GitHub. When the translator provides a new translation message in the Crowdin UI then it will be automatically transferred to the l10n_main ...

  If you want to help us translate Ibexa Open Source, feel free to contribute on the Ibexa project on Crowdin.

  Composer: `se7enxweb/i18n` · PHP ≥ 8.4 · License: GPL-2.0-or-later · Shell · Fork of `ibexa/i18n`

  </details>

- [ibexa-breadcrumbs-bundle](https://github.com/se7enxweb/ibexa-breadcrumbs-bundle) - Basic breadcrumb system for ibexa dxp / ezplatform websites.

  <details><summary>🤝 Official Community Project</summary>

  This is the first version of ibexa breadcrumbs bundle. The intention of this bundle is to make easy the breadcrumb system implementation for the ibexa platform, previously known as ezplatform.

  It should be noted that the location parameter is mandatory, since the way the breadcrumbs are generated is through their pathString

  Composer: `lzr/ibexa-breadcrumbs-bundle` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `todomagichere/ibexa-breadcrumbs-bundle`

  </details>

- [ibexa-migration-bundle](https://github.com/se7enxweb/ibexa-migration-bundle) - This bundle makes it easy to handle Ibexa DXP 4 content upgrades/migrations.

  <details><summary>🤝 Official Community Project</summary>

  This is an upgrade of (tanoconsulting/ibexa-migration-bundle) for Ibexa 5.

  Version ^2.0 was dropped as it conflict with official Ibexa/Migrations.

  Version 1.0.6 includes the support of the ezimageasset field type for Ibexa 4.

  This bundle makes it easy to programmatically deploy changes to Ibexa database structure and contents.

  Composer: `se7enxweb/ibexa-migration-bundle2` · PHP ≥ 8.4 · License: GPL-2.0 · PHP · Fork of `tanoconsulting/ibexa-migration-bundle`

  </details>

- [JMSTranslationBundle](https://github.com/se7enxweb/JMSTranslationBundle) - Puts the Symfony2 Translation Component on steroids.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/jms-translation-bundle` · PHP ≥ 8.3 · License: Apache-2.0 · PHP · Fork of `ibexa/jms-translation-bundle`

  </details>

- [messenger](https://github.com/se7enxweb/messenger) - Repository of the messenger project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/messenger` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/messenger`

  </details>

- [notifications](https://github.com/se7enxweb/notifications) - Repository of the notifications project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/notifications` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/notifications`

  </details>

- [oauth2-server-bundle](https://github.com/se7enxweb/oauth2-server-bundle) - Symfony bundle for the OAuth2 Server.

  <details><summary>☑️ Officially Approved</summary>

  OAuth2ServerBundle is a Symfony bundle integrating the oauth2-server library into Symfony applications.

  This is the 7x edition, se7enxweb/oauth2-server-bundle, maintained for Exponential Platform: the bundle of thephpleague (MIT) with OpenID Connect 1.0 added (ID tokens, discovery, JWKS with key rotation, userinfo, end session, token revocation).

  Composer: `se7enxweb/oauth2-server-bundle` · PHP ^8.2 · License: MIT · PHP · Fork of `ibexa/oauth2-server-bundle`

  </details>

- [phpstan](https://github.com/se7enxweb/phpstan) - Repository of the phpstan project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/phpstan` · PHP ≥ 8.5 · License: proprietary · PHP · Fork of `ibexa/phpstan`

  </details>

- [polyfill-php82](https://github.com/se7enxweb/polyfill-php82) - 7x fork of ibexa/polyfill-php82 for the Exponential Platform DXP 4.6 line, maintained by 7x.

  <details><summary>✅ Officially Supported</summary>

  Issues and pull requests: The upstream README follows unchanged.

  This package provides access to functions not otherwise provided by Symfony Polyfills.

  To use it in your project, add it using Composer: ⏩ composer require ibexa/polyfill-php82

  Composer: `se7enxweb/polyfill-php82` · PHP ≥ 7.4 below 8.8 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/polyfill-php82`

  </details>

- [post-install](https://github.com/se7enxweb/post-install) - Repository of the post-install project.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/post-install` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/post-install`

  </details>

- [repository-forms](https://github.com/se7enxweb/repository-forms) - Bundle provides form-based integration for the Symfony Forms into Repository Value objects in Kernel. - Repository documentation - Value objects - Symfony bundle.

  <details><summary>✅ Officially Supported</summary>

  repository-forms bundle provides form-based integration for the Symfony Forms into Repository Value objects in Kernel. - Repository documentation - Value objects - Symfony bundle

  Composer: `se7enxweb/repository-forms` · PHP ^7.1 or ^8.0 · License: GPL-2.0-or-later · PHP · Fork of `ezsystems/repository-forms`

  </details>

- [rest](https://github.com/se7enxweb/rest) - This bundle adds REST remote API to Ibexa DXP and Ibexa Open Source. See the official documentation or REST API Reference to learn more.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/rest` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/rest`

  </details>

- [search](https://github.com/se7enxweb/search) - See the official documentation to learn more about features of Ibexa DXP and Ibexa Open Source.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/search` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/search`

  </details>

- [solr](https://github.com/se7enxweb/solr) - This package contains the Solr search engine implementation for Ibexa DXP.

  <details><summary>✅ Officially Supported</summary>

  Solr 10 is the only supported version. It requires Java 21+ (see Solr system requirements).

  When upgrading a SolrCloud cluster, note that nodes refuse to join a cluster containing higher-versioned nodes (rolling upgrades only go up, see Solr 9.10 upgrade notes).

  To contribute to this bundle, make sure to run both unit and integration tests (from the ezplatform-kernel repository).

  Composer: `se7enxweb/solr` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/solr`

  </details>

- [standard-design](https://github.com/se7enxweb/standard-design) - This package contains the standard Ibexa DXP design and theme to be handled by ezplatform-design-engine.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/standard-design` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/standard-design`

  </details>

- [symfony-tools](https://github.com/se7enxweb/symfony-tools) - Collection of polyfill (backport) and incubator features for Symfony 3.

  <details><summary>✅ Officially Supported</summary>

  Backports Symfony features so they can be used in earlier versions of Symfony, and proposed features improving Symfony further.

  This bundle is first and foremost aiming to cover needs of eZ Platform, but is placed in own bundle under MIT as we think others can benefit and help collaborate, and to simplify forward and backport ports to and from Symfony itself.

  Composer: `se7enxweb/symfony-tools` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `ezsystems/symfony-tools`

  </details>

- [system-info](https://github.com/se7enxweb/system-info) - 7x Exponential Platform DXP System Info Bundle.

  <details><summary>✅ Officially Supported</summary>

  This bundle provides information about the system Ibexa DXP is running on, intended to help system administrators and Support engineers.

  Composer: `se7enxweb/system-info` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/system-info` · [Packagist](https://packagist.org/packages/se7enxweb/system-info)

  </details>

- [taggify](https://github.com/se7enxweb/taggify) - Small library to create tags by typing.

  <details><summary>☑️ Officially Approved</summary>

  JavaScript · Fork of `ibexa/taggify`

  </details>

- [templated-uri-router](https://github.com/se7enxweb/templated-uri-router) - Fork of hautelook/templated-uri-router. Symfony2 UrlGenerator that provides a RFC-6570 compatible router and URL Generator. Currently it is extremely naive, and incomplete. However, it does what we need it to do.

  <details><summary>✅ Officially Supported</summary>

  Fork of hautelook/templated-uri-router. Symfony2 UrlGenerator that provides a RFC-6570 compatible router and URL Generator. Currently it is extremely naive, and incomplete. However, it does what we need it to do. Contributions are welcome.

  Composer: `se7enxweb/templated-uri-router` · PHP ≥ 8.3 · License: MIT · PHP · Fork of `ibexa/templated-uri-router`

  </details>

- [test-core](https://github.com/se7enxweb/test-core) - This package is considered both internal and experimental, and may change without notice.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/test-core` · PHP ≥ 8.5 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/test-core`

  </details>

- [test-rest](https://github.com/se7enxweb/test-rest) - This package is considered both internal and experimental, and may change without notice.

  <details><summary>✅ Officially Supported</summary>

  The purpose of the package is to provide Ibexa REST testing framework, reducing boilerplate code.

  It is assumed that you already have created an instance of \Ibexa\Contracts\Core\Test\IbexaTestKernel and configured it via phpunit.integration.xml.dist or similar PHPUnit configuration file, together with your ./tests/integration/bootstrap.php.

  The Test case class needs to override getEndpointsToTest static method which should yield EndpointRequestDefinition describing what endpoints and how you want to test.

  Composer: `se7enxweb/test-rest` · PHP ≥ 8.5 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/test-rest`

  </details>

- [ts-config-ibexa](https://github.com/se7enxweb/ts-config-ibexa) - This is the Exponential fork of ibexa/ts-config-ibexa, maintained by 7x (se7enxweb) for Exponential Platform DXP 6.x.

  <details><summary>☑️ Officially Approved</summary>

  This is the Exponential fork of ibexa/ts-config-ibexa, maintained by 7x (se7enxweb) for Exponential Platform DXP 6.x. It keeps the package name @ibexa/ts-config and the ibexa-generate-tsconfig command, so generated files still extend @ibexa/ts-config and ...

  Tests: yarn test (Prettier, ESLint and the unit tests in tests/, run with node --test).

  tsconfig.ibexa.json and a bundle's tsconfig.json start with a // Generated by @ibexa/ts-config comment and are overwritten on every run: there is nothing to edit there by hand, and nothing to commit.

  JavaScript · Fork of `ibexa/ts-config-ibexa`

  </details>

- [twig-components](https://github.com/se7enxweb/twig-components) - Exponential Platform / Ibexa Twig Components is a bundle that enables dynamic component registration and rendering in Exponential Platform / Ibexa applications.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/twig-components` · PHP ≥ 8.4 · License: GPL-2.0-or-later · PHP · Fork of `ibexa/twig-components`

  </details>

### Community bundles

Bundles by the Platform community: Novactive, Kaliop, Open Wide, CJW, Almavia CX, Edgar and many more vendors.

- [AlmaviaCXIbexaRichTextExtraBundle](https://github.com/se7enxweb/AlmaviaCXIbexaRichTextExtraBundle) - Bundle that extend the Ibexa Richtext Editor with new features.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  This bundle extend the Ibexa Richtext Editor with the following features : - add an edit button to embed and images in the editor which allow to edit the corresponding content - add a button to upload a file as an embed in the editor

  Add the lib to your composer.json, run composer require almaviacx/ibexarichtextextrabundle to refresh dependencies.

  Composer: `almaviacx/ibexarichtextextrabundle` · PHP ^7.3 or ^8.0 · License: MIT · JavaScript · Fork of `Novactive/AlmaviaCXIbexaRichTextExtraBundle`

  </details>

- [AlmaviaCXRestrictedSiteAccessBundle](https://github.com/se7enxweb/AlmaviaCXRestrictedSiteAccessBundle) - AlmaviaCX Restricted SiteAccess Bundle provide a restriction of one or more siteaccess by IP addresses for ibexa 4.x in case it is impossible to restrict by nginx/apache or .htaccess.

  <details><summary>🤝 Official Community Project</summary>

  AlmaviaCX Restricted SiteAccess Bundle provide a restriction of one or more siteaccess by IP addresses for ibexa 4.x in case it is impossible to restrict by nginx/apache or .htaccess. Useful for restricting a siteaccess on platform.sh

  Add the lib to your composer.json, run composer require almaviacx/restrictedsiteaccess to refresh dependencies.

  Then inject the bundle in the config\bundles.php of your application.

  The values can be updated according to the project specification

  Composer: `almaviacx/restrictedsiteaccess` · PHP ≥ 7.4 · License: MIT · PHP · Fork of `Novactive/AlmaviaCXRestrictedSiteAccessBundle`

  </details>

- [AlmaviaCXSyllabsBundle](https://github.com/se7enxweb/AlmaviaCXSyllabsBundle) - Bundle which provide an interface for the Syllabs API.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `almaviacx/syllabsbundle` · PHP ^7.2 · License: MIT · PHP · Fork of `Novactive/AlmaviaCXSyllabsBundle`

  </details>

- [BcDocumentReaderBundle](https://github.com/se7enxweb/BcDocumentReaderBundle) - This bundle implements a solution to detect file download links within XMLBlock content object attribute content and display the document helper applications which the user can use to open the file documents.

  <details><summary>🤝 Official Community Project</summary>

  Using BC Document Reader under the terms of the GNU GPL is free (as in freedom).

  This solution provides the following twig filters and functions

  This solution was created to provide for a common set of customer website requirements regarding document accessibility.

  Composer: `brookinsconsulting/bcdocumentreaderbundle` · PHP ≥ 5.0.0 · License: GPL-2.0+ · PHP · Fork of `brookinsconsulting/BcDocumentReaderBundle`

  </details>

- [CjwAdminBundle](https://github.com/se7enxweb/CjwAdminBundle) - Technology Study for an AngularJS/eZ REST API based backend.

  <details><summary>🤝 Official Community Project</summary>

  Please note: CJW Admin for eZ Publish/eZ Platform is a technology study only.

  Like most eZ developers, we at CJW Network have used Exponential for years in a very traditional way with server side rendering only, somethings augmented with progressive enhancement for some few features.

  In first steps AngularJS proved to be very versatile for realising complex interactive forms. Once we were confident with the technology, we realized that AngularJS provides a high level of modularity.

  JavaScript · Fork of `cjw-network/CjwAdminBundle`

  </details>

- [CjwConfigProcessorBundle](https://github.com/se7enxweb/CjwConfigProcessorBundle) - A bundle for the content management system Ibexa Platform / eZPlatform and the popular Symfony framework. Parses and later displays the internal Symfony configuration in a readable way to provide a better development ...

  <details><summary>🤝 Official Community Project</summary>

  This is the se7enxweb fork of the 2.x line (eZ Platform 2.5, Symfony 3.4), published as se7enxweb/cjw-config-processor. It replaces cjw-network/cjw-config-processor, so a project that requires the fork gets it under both names. It runs on PHP 7.1 to 8.5.

  This Bundle has been created to serve the function of parsing / processing the existing parameter-/options array that exists within a standard Symfony and especially eZ - / Ibexa - Platform app.

  Composer: `se7enxweb/cjw-config-processor` · PHP ≥ 7.1 · License: GPL-2.0-only · PHP · Fork of `cjw-network/CjwConfigProcessorBundle` · [Packagist](https://packagist.org/packages/se7enxweb/cjw-config-processor)

  </details>

- [CjwPublishToolsBundle](https://github.com/se7enxweb/CjwPublishToolsBundle) - For Exponential 5 and Symfony.

  <details><summary>🤝 Official Community Project</summary>

  coolscreen.de - enterprise internet - coolscreen.de JAC Systeme - www.jac-systeme.de Webmanufaktur - www.webmanufaktur.ch

  The CjwPublishToolsBundle is an extension for Exponential 5 and Symfony.

  This Bundle provides basic templating tools for building Websites with Exponential 5 similar to Exponential 4.

  PHP · Fork of `cjw-network/CjwPublishToolsBundle`

  </details>

- [crevillo-ezplatform-sylius](https://github.com/se7enxweb/crevillo-ezplatform-sylius) - Exponential aka eZPlatform and sylius together in one distro.

  <details><summary>☑️ Officially Approved</summary>

  eZ Platform is the 6th generation of Exponential, it is built on top of Symfony framework (Full Stack). It has been in development since 2011, and official part of the Exponential Platform 5.x as "Platform stack" since 2012.

  The Exponential 5 repository, mostly maintained for backwards compatibility, integrates Exponential Legacy.

  TL;DR; minimum PHP 5.4.4 and higher, using mod_php or php-fpm.

  Unlike Exponential Platform 5, eZ Platform don't ship with Exponential (4.x). Legacy can however still be installed using Composer, as explained on

  PHP · Fork of `crevillo/ezplatform-sylius`

  </details>

- [datatables-bundle](https://github.com/se7enxweb/datatables-bundle) - For Symfony.

  <details><summary>☑️ Officially Approved</summary>

  This bundle provides convenient integration of the popular DataTables jQuery library for realtime Ajax tables in your Symfony 6.3+ application.

  Unlike other bundles providing similar functionality we decoupled the implementation of the DataTables logic completely from the source of the data. Therefore it is possible to implement your own custom adapters for every possible data source.

  Composer: `omines/datatables-bundle` · PHP ≥ 8.1 · License: MIT · PHP · Fork of `omines/datatables-bundle`

  </details>

- [ddev-ibexa4-solr](https://github.com/se7enxweb/ddev-ibexa4-solr) - Ibexa 4 Apache Solr installation for DDEV.

  <details><summary>☑️ Officially Approved</summary>

  This repository allows you to quickly install Apache Solr for Ibexa 4+ into a Ddev project using just ddev get ddev/ddev-ibexa4-solr. It follows the Ibexa 4.4 configuration recipe.

  Shell · Fork of `Novactive/ddev-ibexa4-solr`

  </details>

- [doctrine-cache-bundle](https://github.com/se7enxweb/doctrine-cache-bundle) - Symfony2 Bundle for Doctrine Cache.

  <details><summary>✅ Officially Supported</summary>

  This bundle is deprecated; it will not be updated for Symfony 5. If you want to use doctrine/cache in Symfony, please configure the services manually. When using Symfony, we no longer recommend configuring doctrine/cache through this bundle.

  Composer: `se7enxweb/doctrine-cache-bundle` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `doctrine/DoctrineCacheBundle`

  </details>

- [DoctrineBundle](https://github.com/se7enxweb/DoctrineBundle) - Symfony Bundle for Doctrine ORM and DBAL.

  <details><summary>✅ Officially Supported</summary>

  The Doctrine Project is the home of a selected set of PHP libraries primarily focused on providing persistence services and related functionality. Its prize projects are a Object Relational Mapper and the Database Abstraction Layer it is built on top of.

  Object relational mapper (ORM) for PHP that sits on top of a powerful database abstraction layer (DBAL). One of its key features is the option to write database queries in a proprietary object oriented SQL dialect called Doctrine Query Language (DQL) ...

  Composer: `se7enxweb/doctrine-bundle` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `doctrine/DoctrineBundle`

  </details>

- [DoctrineMongoDBBundle](https://github.com/se7enxweb/DoctrineMongoDBBundle) - Integrates Doctrine MongoDB ODM with Symfony.

  <details><summary>☑️ Officially Approved</summary>

  This bundle integrates the Doctrine2 MongoDB Object Document Mapper (ODM) library into Symfony so that you can persist and retrieve objects to and from MongoDB.

  Documentation on how to install and use this bundle is available in the Symfony documentation.

  The current version of this bundle has the following requirements: PHP 8.1 or newer is required ext-mongodb 1.5 or newer  Symfony 6.4 or newer is required

  Composer: `doctrine/mongodb-odm-bundle` · PHP ^8.1 · License: MIT · PHP · Fork of `doctrine/DoctrineMongoDBBundle`

  </details>

- [DpnXmlSitemapBundle](https://github.com/se7enxweb/DpnXmlSitemapBundle) - This bundle generates XML sitemaps for your favourite search engine by extracting sitemap information out of your application's routes. Additionally, you can create your own generators to provide URLs.

  <details><summary>☑️ Officially Approved</summary>

  This bundle generates XML sitemaps for your favourite search engine by extracting sitemap information out of your application's routes. Additionally, you can create your own generators to provide URLs. The sitemap(s) generated follow the sitemap protocol.

  NOTE: Only routes without parameters may be exposed in this way. For routes with parameters, you must create a custom generator (see below).

  For more complex routes that have parameters, you must create a custom generator.

  Composer: `dpn/xml-sitemap-bundle` · License: MIT · PHP · Fork of `bjo3rnf/DpnXmlSitemapBundle`

  </details>

- [EabCommentBundle](https://github.com/se7enxweb/EabCommentBundle) - An integration of FOSCommentBundle with Exponential.

  <details><summary>🤝 Official Community Project</summary>

  Yet another comments bundle! EABCommentBundle is an integration of FOSCommentBundle with eZ Publish.

  fos_comment_api: resource: "../../vendor/friendsofsymfony/comment-bundle/FOS/CommentBundle/Resources/config/routing.yml" prefix: /api type: rest defaults: { format: html }

  Explanation: because this bundle override FOSCommentBundle we have to define the resource using its file path instead of resource: "@FOSCommentBundle/Resources/config/routing.yml".

  PHP · Fork of `eab-dev/EabCommentBundle`

  </details>

- [EabRelatedNodesBundle](https://github.com/se7enxweb/EabRelatedNodesBundle) - Exponential 5 bundle providing a very simple Related Nodes (Related Locations) datatype for Exponential 5.

  <details><summary>🤝 Official Community Project</summary>

  Fields using the Related Nodes datatype can be accessed or displayed using the Symfony stack. To edit them you need to use the legacy stack.

  The datatype does not check that locations/nodes exist or can be accessed by the current user. You will need to write your own code to do that.

  PHP ezpublish/console Exponential:legacybundles:install_extensions PHP ezpublish/console Exponential:legacy:script bin/php/ezpgenerateautoloads.php PHP ezpublish/console cache:clear --no-warmup --env=prod

  Composer: `eab/relatednodesbundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/EabRelatedNodesBundle`

  </details>

- [EabShareButtonsBundle](https://github.com/se7enxweb/EabShareButtonsBundle) - An Exponential 5 bundle extending EzSystemsShareButtonsBundle to add a provider for Pinterest.

  <details><summary>🤝 Official Community Project</summary>

  So far, it just adds one more button provider, for Pinterest. This bundle only provides the 'Any image' button type (see the Pinterest Widget builder).

  Composer: `eab/share-buttons-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/EabShareButtonsBundle`

  </details>

- [EasyAdminBundle](https://github.com/se7enxweb/EasyAdminBundle) - EasyAdmin is a fast, beautiful and modern admin generator for Symfony applications.

  <details><summary>☑️ Officially Approved</summary>

  easyadmin-demo is a complete Symfony application that showcases EasyAdmin features. It's based on the Symfony Demo project.

  EasyAdmin ships a DDEV environment, which allows you to run EasyAdmin in a Symfony Framework project providing example entities and CRUD Controllers.

  Composer: `easycorp/easyadmin-bundle` · PHP ≥ 8.0.2 · License: MIT · PHP · Fork of `EasyCorp/EasyAdminBundle`

  </details>

- [EdgarCronBundle](https://github.com/se7enxweb/EdgarCronBundle) - This command will list all commands extending "AbstractCron" class and defined as service tagged with "edgar.cron".

  <details><summary>🤝 Official Community Project</summary>

  You can define specific cron expression for each command as cron and prioritize them.

  Composer: `edgar/cron-bundle` · PHP ≥ 7.1 · License: GPL-2.0-only · PHP · Fork of `Novactive/EdgarCronBundle`

  </details>

- [EWZRecaptchaBundle](https://github.com/se7enxweb/EWZRecaptchaBundle) - This bundle provides easy reCAPTCHA form field for Symfony.

  <details><summary>☑️ Officially Approved</summary>

  NOTE: This Bundle lets the client browser choose the secure https or unsecure http API.

  Another method would consist to pass the validation constraints as an options of your FormType. This way, your data class contains only meaningful properties. If we take the example from above, the buildForm method would look like this.

  The form template resource is now auto registered via an extension of the container. However, you can always implement your own custom form widget.

  Composer: `excelwebzone/recaptcha-bundle` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `Novactive/EWZRecaptchaBundle`

  </details>

- [exp-file-mailer-bundle](https://github.com/se7enxweb/exp-file-mailer-bundle) - Keep every outgoing mail of an Exponential Platform dev or staging site as .eml files: Bcc recorded, allow-list relay, retention, console commands and an admin viewer.

  <details><summary>✅ Officially Supported</summary>

  Outgoing mail of a dev or staging site must never reach real people, yet testers must be able to read every message the site sends.

  Older installs (Exponential 4.7 / Platform 5.4 on SwiftMailer) have no Symfony Mailer; see "Legacy / built-in" below for what the kernel itself offers.

  On Exponential Platform open it on the admin siteaccess, /admin/file-mailer/: the admin siteaccess already requires a login, and policy: setup/administrate limits it to administrators.

  Each mail is two files with the same id (20261214-100254-396127-90cc368e): .eml and .json.

  Composer: `se7enxweb/exp-file-mailer-bundle` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-file-mailer-bundle)

  </details>

- [exp-image-variations-bundle](https://github.com/se7enxweb/exp-image-variations-bundle) - Exact-size, responsive image variations for Exponential Platform: fill/scale_min/pad filters, variation sets rendered as srcset or picture with AVIF and WebP.

  <details><summary>✅ Officially Supported</summary>

  Responsive images for Exponential Platform with image variations that come out at exactly the size the design asks for, and markup that lets the browser pick the right file.

  The same filters for the legacy kernel (image.ini) are in the sibling extension se7enxweb/exp_image_filters.

  This bundle adds a cover scale that fills the target size (scale_min), an exact size without distortion (fill, which keeps the focal point in view), padding (pad), AVIF and WebP file names, and variation sets that render as srcset/sizes or markup with the ...

  Composer: `se7enxweb/exp-image-variations-bundle` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-image-variations-bundle)

  </details>

- [exp-response-headers-bundle](https://github.com/se7enxweb/exp-response-headers-bundle) - Response headers for Exponential Platform in one YAML file: rules by siteaccess, route, path, content type, status and method, a safe security set, HTTP cache friendly, and a debug command.

  <details><summary>✅ Officially Supported</summary>

  Response headers for an Exponential Platform site, defined in one YAML file instead of being spread over controllers, Twig templates, the legacy settings and the web server configuration.

  Siteaccess and content type matching use the platform kernel when it is there (ibexa/core, provided by se7enxweb/exponential-platform-dxp-core); without it the bundle works as a plain Symfony bundle and those conditions simply never match.

  Composer: `se7enxweb/exp-response-headers-bundle` · PHP ≥ 7.4 · License: GPL-2.0-or-later · PHP · [Packagist](https://packagist.org/packages/se7enxweb/exp-response-headers-bundle)

  </details>

- [ExtendFormBuilderFieldsBundle](https://github.com/se7enxweb/ExtendFormBuilderFieldsBundle) - Demo Bundle - Extending FormBuilder Fields using eZ Platform Enterprise v2.3+.

  <details><summary>☑️ Officially Approved</summary>

  eZ Platform Enterprise v2.3 came with the FormBuilder Features. You can find more information in this blog about its functionality.

  The first thing comes into consideration is about its Extendability.

  The aim of this bundle is to discover how above requirements can be achieved.

  The good news here is if you are already familar with Symfony Forms and have created some of them in the past by extending the AbstractType class, you will not be really challenged to add new Field in eZ Platform.

  PHP · Fork of `arfaram/ExtendFormBuilderFieldsBundle`

  </details>

- [ez5_cheatsheet](https://github.com/se7enxweb/ez5_cheatsheet) - In order to have a better experience with this cheatsheet, please visit: (beta version).

  <details><summary>☑️ Officially Approved</summary>

  This is intended as a quick reference and showcase. For more complete info, see official documentation on

  This cheatsheet is specifically Exponential's 5.3+ (and &gt;= 2014.03) of Exponential Community and plateform versions.

  Fork of `dspe/ez5_cheatsheet`

  </details>

- [EzAccordionBlockBundle](https://github.com/se7enxweb/EzAccordionBlockBundle) - Adding Landingpage accordion block in eZ Platform 1.x Enterprise Edition.

  <details><summary>🤝 Official Community Project</summary>

  EzAccordionBlockBundle provide a new accordion block in the landingpage in the page edit mode.

  Create a new "accordion" ContentType within the "Content" group. ! do not change the ContentType name.

  PHP · Fork of `arfaram/EzAccordionBlockBundle`

  </details>

- [EzBlogBundle](https://github.com/se7enxweb/EzBlogBundle) - Repository showing you step by step how to create a simple blog in pure Exponential 5.

  <details><summary>🤝 Official Community Project</summary>

  HTML · Fork of `lolautruche/EzBlogBundle`

  </details>

- [EzCoreExtraBundle](https://github.com/se7enxweb/EzCoreExtraBundle) - Extra features for Exponential Platform (v1.x compatible with Exponential 5.4).

  <details><summary>🤝 Official Community Project</summary>

  Lets you configure variables to inject within your view template configuration. This avoids you to create custom controllers when you need to add a few simple variables to your view.

  Lets you define Twig global variables that will be available only in the current SiteAccess.

  Simplifies calls to $this-&gt;isGranted() from inside controllers and is_granted() from within templates when checking against Ibexa inner permission system (module/function/valueObject).

  Composer: `se7enxweb/ez-core-extra-bundle` · License: MIT · PHP · Fork of `lolautruche/EzCoreExtraBundle` · [Packagist](https://packagist.org/packages/se7enxweb/ez-core-extra-bundle)

  </details>

- [ezcs](https://github.com/se7enxweb/ezcs) - This repository contains the configuration for various tools to check the eZ coding standards in different languages. See the README file in each directory for more info.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `ezsystems/ezcs` · License: GNU General Public License v2.0 · PHP · Fork of `Novactive/ezcs`

  </details>

- [EzCustomScheduleBlockTemplateBundle](https://github.com/se7enxweb/EzCustomScheduleBlockTemplateBundle) - Customizing eZ Platform 1.x schedule block template.

  <details><summary>🤝 Official Community Project</summary>

  This Bundle is using and extending the same example demonstrated in Create a Schedule Block for Featured Articles

  Important: This bundle is using article with image as Content relation (single) (aka ezobjectrelation). This is the article default ContetType delivered with the eZ Platform Enterprise Edition clean Installation.

  PS: The tutorial example (see link above) is using a simple image FieldType.

  PHP · Fork of `arfaram/EzCustomScheduleBlockTemplateBundle`

  </details>

- [ezdemositemenubundle](https://github.com/se7enxweb/ezdemositemenubundle) - This bundle build a navigation in the same way like using KnpMenuBundle.

  <details><summary>🤝 Official Community Project</summary>

  Ez demo site Menu Bundle is an extract of eZPlatform DemoBundle to create the menu using KnpMenuBundle

  This bundle helps developer to add first level menu and to keep this bundle as example for custom implementation.

  Note: Be sure that KnpMenuBundle is installed and activated in AppKernel.php

  Composer: `arfaram/ezdemositemenubundle` · PHP · Fork of `arfaram/ezdemositemenubundle`

  </details>

- [eZExceedBundle](https://github.com/se7enxweb/eZExceedBundle) - Symfony / Exponential Platform bundle providing the eZ Exceed solution.

  <details><summary>🤝 Official Community Project</summary>

  Exponential 5.x bundle for eZ Exceed. This is an add on to the ezexceed Exponential extension. For installation instructions see the eZ Exceed guide.

  Composer: `keyteqlabs/ezexceedbundle` · PHP · Fork of `brookinsconsulting/eZExceedBundle`

  </details>

- [ezidentitymanagementbundle](https://github.com/se7enxweb/ezidentitymanagementbundle) - An eZPublish5 / eZPlatform bundle designed to cater all your needs for custom user authentication scenarios.

  <details><summary>🤝 Official Community Project</summary>

  An eZ5 bundle designed to cater all your needs for custom user authentication scenarios: - log in user by his IP - log in user using his email instead of login - get user accounts from an LDAP server (including MS Active Directory) - get user accounts from an ...

  The base idea is that it should be easy to swap/add remote user services without having to learn the intricate details of the Symfony auth component (firewall/authenticator/userprovider/factory).

  Composer: `kaliop/identitymanagementbundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `kaliop-uk/ezidentitymanagementbundle`

  </details>

- [eziftttbundle](https://github.com/se7enxweb/eziftttbundle) - IFTTT Exponential 5 connector.

  <details><summary>🤝 Official Community Project</summary>

  Of course, IFTTT.com doesn't have native Exponential integration, nor custom web hooks. But it is actually quite easy to re-use the WordPress one, that relies on the WordPress XML-RPC API.

  Enable the WordPress channel on your IFTTT.com account. Use your site's URL, username and password.

  The provided user & password must of course match a user who has permissions to create folders at the Content root. And that's pretty much it.

  Composer: `bdunogier/eziftttbundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `lolautruche/eziftttbundle`

  </details>

- [EzLandingPageLayoutsBundle](https://github.com/se7enxweb/EzLandingPageLayoutsBundle) - Adding layouts to eZ Platform 1.x Enterprise Edition.

  <details><summary>🤝 Official Community Project</summary>

  This bundle will add some layouts (see screenshot in doc folder) to the standard Landingpage. Each of this layouts is using one or more zones. The content of the landingpage will be added later as blocks in the different zones.

  Tested with Ez Platform Enterprise Edition 1.7.0 LTS (clean installation)

  Change the first line with your root or base Template location. More on how to create root Template can be found here Content rendering configuration

  Twig · Fork of `arfaram/EzLandingPageLayoutsBundle`

  </details>

- [ezloremipsumbundle](https://github.com/se7enxweb/ezloremipsumbundle) - A bundle for eZPublish5 / eZPlatform dedicated to mass-creation of sample/test content.

  <details><summary>🤝 Official Community Project</summary>

  type: loop repeat: 5 steps: - type: content mode: create content_type: folder parent_location: 2 attributes: name: "Folder (loop:iteration) - (faker:sentence(3))" references: - attribute: location_id identifier: parent_folder_loc overwrite: true - type ...

  As you can probably guess from the above, this code will create a total of 20 contents of type 'Folder', nested in 2 levels, with each top-level folder having 3 children. The names of the top-level folders include 3 random latin words each.

  Composer: `kaliop/ezloremipsumbundle` · PHP ≥ 5.6 · License: GPL-2.0 · PHP · Fork of `kaliop-uk/ezloremipsumbundle`

  </details>

- [ezmigrationbundle](https://github.com/se7enxweb/ezmigrationbundle) - This bundle makes it easy to handle eZ Platform content upgrades/migrations.

  <details><summary>🤝 Official Community Project</summary>

  This bundle makes it easy to programmatically deploy changes to eZPlatform / Exponential 5 database structure and contents.

  You can think of it as the grandson of the legacy ezxmlinstaller extension.

  Please make sure that you have the bundle registered in the kernel as well. Check app/appKernel.php (for Exponential ezpublish/EzPublishKernel.php)

  public function registerBundles() { $bundles = array( ... more stuff here ... new \Kaliop\eZMigrationBundle\EzMigrationBundle() ); }

  Composer: `se7enxweb/ezmigrationbundle` · PHP ≥ 5.6 · License: GPL-2.0-or-later · PHP · Fork of `Novactive/ezmigrationbundle` · [Packagist](https://packagist.org/packages/se7enxweb/ezmigrationbundle)

  </details>

- [ezpricesbundle](https://github.com/se7enxweb/ezpricesbundle) - Repository of the ezpricesbundle project.

  <details><summary>🤝 Official Community Project</summary>

  PHP · Fork of `crevillo/ezpricesbundle`

  </details>

- [ezpublish-informaticatrentina-project](https://github.com/se7enxweb/ezpublish-informaticatrentina-project) - Installation of the eZ-Publish Informatica Trentina environment Installation guide.

  <details><summary>☑️ Officially Approved</summary>

  Sostituire all'interno dell'installazione il file composer.json con il file presente in questo repository

  Nel site.ini.append.php del proprio siteaccess aggiungere le seguenti righe per atttivare le estensioni

  (ExtensionSettings) ActiveAccessExtensions()=ezjscore ActiveAccessExtensions()=ezmultiupload ActiveAccessExtensions()=eztags ActiveAccessExtensions()=ezflip ActiveAccessExtensions()=ezautosave ActiveAccessExtensions()=ezoe ActiveAccessExtensions()=ezformtoken ...

  Composer: `informaticatrentina/ezp-project` · PHP ≥ 5.3.17 · License: GPL-2.0 · Fork of `trentinodigitale/ezp-project`

  </details>

- [ezpublish-tools-bundle](https://github.com/se7enxweb/ezpublish-tools-bundle) - Novactive tools for Exponential 5.

  <details><summary>🤝 Official Community Project</summary>

  Finally, in order to homogenize commit messages across contributors (and to ease generation of the CHANGELOG), please apply this Git commit message hook onto your local repository.

  Composer: `novactive/ezpublish-tools-bundle` · License: MIT · PHP · Fork of `Novactive/ezpublish-tools-bundle`

  </details>

- [EzRelatedInverseContentBundle](https://github.com/se7enxweb/EzRelatedInverseContentBundle) - Repository of the EzRelatedInverseContentBundle project.

  <details><summary>🤝 Official Community Project</summary>

  PHP · Fork of `arfaram/EzRelatedInverseContentBundle`

  </details>

- [ezrestdemobundle](https://github.com/se7enxweb/ezrestdemobundle) - Repository of the ezrestdemobundle project.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `arfaram/ezrestdemobundle` · License: MIT · PHP · Fork of `arfaram/ezrestdemobundle`

  </details>

- [ezseobundle](https://github.com/se7enxweb/ezseobundle) - 7x Novactive Exponential / eZ Platform SEO Bundle.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Novactive eZ SEO Bundle is an Ibexa Platform bundle for SEO management simplifications.

  Composer: `se7enxweb/ezseobundle` · PHP ^8.1 · License: MIT · PHP · Fork of `Novactive/NovaeZSEOBundle` · [Packagist](https://packagist.org/packages/se7enxweb/ezseobundle)

  </details>

- [EzSyliusBundle](https://github.com/se7enxweb/EzSyliusBundle) - Bridge between DemoBundle and Sylius.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `crevillo/ezsyliusbundle` · License: GPL-2.0 · Twig · Fork of `crevillo/EzSyliusBundle`

  </details>

- [eztagsattributetype](https://github.com/se7enxweb/eztagsattributetype) - An attribute type tags to the Landing Page blocks for eZ Platform.

  <details><summary>🤝 Official Community Project</summary>

  This bundle allows you to add a new attribute type tags to the block definition. It requires the NetgenTags Bundle.

  Below is an example on how to access the data in a custom BlockListener.

  Composer: `arfaram/eztagsattributetype` · PHP ^7.3 · License: GPL-2.0-only · PHP · Fork of `brookinsconsulting/eztagsattributetype`

  </details>

- [EzURLTranslatorBundle](https://github.com/se7enxweb/EzURLTranslatorBundle) - Url Translation for eZ Platform.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `crevillo/ezurltranslatorbundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · Fork of `crevillo/EzURLTranslatorBundle`

  </details>

- [ezworkflowenginebundle](https://github.com/se7enxweb/ezworkflowenginebundle) - A workflow engine for eZPublish5 / eZPlatform.

  <details><summary>🤝 Official Community Project</summary>

  type: content mode: update new_remote_id: pippo match: content_id: workflow:signal:content_id

  In plain words, this means: when any content is hidden, set its 'remote_id' value to 'pippo'.

  Also, if you have enabled 'debug' level logging for Symfony, you will find that any time an Exponential signal is emitted, the workflow engine add to the log 1 or 2 lines with information about its actions.

  Q: how can I find out which content/location the current workflow is dealing with?

  Composer: `kaliop/ezworkflowenginebundle` · PHP ≥ 5.6 · License: GPL-2.0 · PHP · Fork of `kaliop-uk/ezworkflowenginebundle`

  </details>

- [EzXmlSitemapBundle](https://github.com/se7enxweb/EzXmlSitemapBundle) - Simple Exponential Symfony Stack Sitemap Generator.

  <details><summary>🤝 Official Community Project</summary>

  This works, but could use a lot more configuration options to be (sitemap index, proper multisite support, options for class limiting, etc.) and removing hard coded values to configurations.

  Composer: `janit/ezxmlsitemap-bundle` · PHP · Fork of `juanolon/EzXmlSitemapBundle`

  </details>

- [FkrCssURLRewriteBundle](https://github.com/se7enxweb/FkrCssURLRewriteBundle) - A small assetic filter for Symfony to fix all url paths at css documents to correct urls.

  <details><summary>☑️ Officially Approved</summary>

  A small assetic filter for Symfony2 to fix all url paths in css documents to correct urls. It also provides easy resource linking across platforms.

  You can link images from other bundles by using the @ annotation. For example if you write this in you css file

  Composer: `fkr/cssurlrewrite-bundle` · PHP ≥ 5.3.2 · License: MIT · PHP · Fork of `fkrauthan/FkrCssURLRewriteBundle`

  </details>

- [FOSJsRoutingBundle](https://github.com/se7enxweb/FOSJsRoutingBundle) - A pretty nice way to expose your Symfony routing to client applications.

  <details><summary>✅ Officially Supported</summary>

  This bundle allows you to expose your routing in your JavaScript code. That means you'll be able to generate URL with given parameters like you can do with the Router component provided in the Symfony2 core.

  This is a port of the Symfony 1.x plugin: chCmsExposeRoutingPlugin.

  Composer: `se7enxweb/friendsofsymfony-jsrouting-bundle` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `FriendsOfSymfony/FOSJsRoutingBundle`

  </details>

- [friendsofsymfony-http-cache-bundle](https://github.com/se7enxweb/friendsofsymfony-http-cache-bundle) - Use the FOSHttpCache library in your Symfony2 projects.

  <details><summary>✅ Officially Supported</summary>

  This bundle offers tools to improve HTTP caching with Symfony2. It provides global configuration options to set caching headers based on the path, controller and other aspects of the request.

  Documentation is available at Read the Docs: docs for version 1.x, docs for current version.

  This bundle is fully functional with Varnish and used in production in several systems. With nginx, many features are supported too.

  Work for using the Symfony built-in HttpCache is in progress.

  Composer: `se7enxweb/friendsofsymfony-http-cache-bundle` · PHP ^5.4 or ^7.0 or ^8.0 · License: MIT · PHP · Fork of `lolautruche/FOSHttpCacheBundle`

  </details>

- [GampBundle](https://github.com/se7enxweb/GampBundle) - Google Analytics Measurement Protocol bundle for Symfony.

  <details><summary>☑️ Officially Approved</summary>

  This command requires you to have Composer installed globally, as explained in the installation chapter of the Composer documentation.

  This bundle exposes the service gamp.analytics. It is a non shared service, i.e. each time you retrieve the service you'll get a new instance.

  Refer to the library's documentation for other remaining methods and examples, they all work. This library 100% supports all GAMP features.

  four_labs_gamp: protocol_version: 1 tracking_id: UA-XXXXXXX-X use_ssl: true anonymize_ip: false async_requests: true sandbox: true

  Composer: `fourlabs/gamp-bundle` · PHP ≥ 5.5 · License: MIT · PHP · Fork of `Novactive/GampBundle`

  </details>

- [icalBundle](https://github.com/se7enxweb/icalBundle) - Symfony Bundle to manage .ics iCal file (creating and eventually reading).

  <details><summary>☑️ Officially Approved</summary>

  Composer: `welp/ical-bundle` · PHP ≥ 5.6 · License: MIT · PHP · Fork of `Novactive/icalBundle`

  </details>

- [JjalvarezlPDFjsViewerBundle](https://github.com/se7enxweb/JjalvarezlPDFjsViewerBundle) - PDF.js bundle for Symfony 4.

  <details><summary>☑️ Officially Approved</summary>

  This bundle provides a simple integration of the "PDF.JS library" from mozilla into Symfony 4 with different custom parameters.

  Following features are supported: Access to pdf outside from web directory. Customizable pdf viewer options.  PDF.js incorporated until 23/03/2017.

  Here you can play with this parameters as you wish for customize the pdf viewer.

  You can always be a contributor or you can add an issue here

  Composer: `jjalvarezl/pdfjs-viewer-bundle` · PHP ≥ 5.3.2 · License: MIT · JavaScript · Fork of `todomagichere/JjalvarezlPDFjsViewerBundle`

  </details>

- [KeyMediaBundle](https://github.com/se7enxweb/KeyMediaBundle) - Symfony / Exponential Platform bundle for KeyMedia.

  <details><summary>🤝 Official Community Project</summary>

  Run a Composer update, and the bundle will be automagically installed.

  Then, in your global parameters.yml, define which siteaccess or siteaccess group KeyMedia should be activated for. Make sure you don’t activate it for your admin (back office) siteaccess, else some of its views will get borked.

  If you don’t want to use any of the named downscales, you can provide an array with width and height values just as before;

  Composer: `keyteqlabs/keymedia-ezpublish-bundle` · PHP · Fork of `KeyteqLabs/KeyMediaBundle`

  </details>

- [KnpMenuBundle](https://github.com/se7enxweb/KnpMenuBundle) - Object Oriented menus for your Symfony project.

  <details><summary>☑️ Officially Approved</summary>

  The KnpMenuBundle integrates the KnpMenu PHP library with Symfony. This means easy-to-implement and feature-rich menus in your Symfony application!

  This bundle's job is to integrate a standalone PHP menu library called KnpMenu. You can learn a lot more about how this library works by reading that library's documentation.

  This library is maintained by the following people (alphabetically sorted) : - @garak - @stof

  This bundle was originally ported from ioMenuPlugin, a menu plugin for symfony1. It has since been developed by knpLabs and the Symfony community.

  Composer: `knplabs/knp-menu-bundle` · PHP ^8.1 · License: MIT · PHP · Fork of `KnpLabs/KnpMenuBundle`

  </details>

- [kueueingbundle](https://github.com/se7enxweb/kueueingbundle) - A Symfony Bundle offering functionality related to message queuing systems.

  <details><summary>☑️ Officially Approved</summary>

  As of now the only messaging broker supported is RabbitMQ via the RabbitMqBundle; other brokers supporting the AMQP protocol (version 0.9) are likely to work but untested.

  TAKE CARE about security when using it: you generally do NOT want to allow anyone to be able to post commands to the queue and execute them blindly.

  We will now configure the server so that console commands execution can be delegated to remote systems. For a start, the same Symfony installation will be used both as message producer and consumer.

  Composer: `kaliop/queueingbundle` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/kueueingbundle`

  </details>

- [kueueingbundle-demos](https://github.com/se7enxweb/kueueingbundle-demos) - Demos for the Kaliop Queueing Bundle.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `kaliop/queueingbundle-demos` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/kueueingbundle-demos`

  </details>

- [kueueingbundle-kinesis](https://github.com/se7enxweb/kueueingbundle-kinesis) - Adds support for AWS Kinesis to the Kaliop Queueing Bundle.

  <details><summary>☑️ Officially Approved</summary>

  It has been given its own bundle because it has higher requirements than the base Queueing Bundle

  Composer: `kaliop/queueingbundle-kinesis` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/kueueingbundle-kinesis`

  </details>

- [kueueingbundle-sqs](https://github.com/se7enxweb/kueueingbundle-sqs) - Kaliop Queueing Bundle - Amazon SQS plugin.

  <details><summary>☑️ Officially Approved</summary>

  Adds support for AWS Simple Queueing Service to the Kaliop Queueing Bundle

  It has been given its own bundle because it has higher requirements than the base Queueing Bundle

  If you want to run the test suite outside of Travis, you will need to

  If you find any discrepancy between the way routing keys are matched by RabbitMQ and by this bundle, please report it as a bug.

  Composer: `kaliop/queueingbundle-sqs` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/kueueingbundle-sqs`

  </details>

- [kueueingbundle-stomp](https://github.com/se7enxweb/kueueingbundle-stomp) - Kaliop Queueing Bundle - STOMP plugin.

  <details><summary>☑️ Officially Approved</summary>

  Adds support for the STOMP protocol to the Kaliop Queueing Bundle

  STOMP is a protocol used by multiple messaging brokers, such as ActiveMQ, Apache Apollo and RabbitMQ (but we suggest you use AMQP to communicate with RabbitMQ, which is supported natively by the Queueing Bundle)

  Currently the bundle is tested using Apache Apollo and Apache ActiveMQ.

  This bundle does add back support for routing-keys. It also strives to replicate the same messaging pattern regardless of the broker in use. The way to achieve that differs with each broker.

  Composer: `kaliop/queueingbundle-stomp` · License: GPL-2.0 · PHP · Fork of `kaliop-uk/kueueingbundle-stomp`

  </details>

- [lexik-translation-bundle](https://github.com/se7enxweb/lexik-translation-bundle) - This Symfony bundle allow to import translation files content into the database and provide a GUI to edit translations.

  <details><summary>✅ Officially Supported</summary>

  The bundle overrides the translator service and provides a DatabaseLoader. Database translations content is loaded last so it overrides content from xliff, yml and PHP translations files.

  Composer: `se7enxweb/lexik-translation-bundle` · PHP ^5.6 or ^7.0 or ^8.0 · License: MIT · PHP · Fork of `lexik/LexikTranslationBundle`

  </details>

- [LiipImagineBundle](https://github.com/se7enxweb/LiipImagineBundle) - Symfony Bundle to assist in imagine manipulation using the imagine library.

  <details><summary>☑️ Officially Approved</summary>

  This bundle provides an image manipulation abstraction toolkit for Symfony-based projects.

  Suppose you defined a my_thumb filter set, which can be configured to perform any number of different transformations. The simplest invocation would be to pipe the path of your image to the provided imagine_filter Twig filter.

  This project is released with a Contributor Code of Conduct. By participating in this project you agree to abide by its terms.

  Using this package is similar to all Symfony bundles. The following steps must be performed

  Composer: `se7enxweb/liip-imagine-bundle` · PHP ^7.2 or ^8.0 · License: MIT · PHP · Fork of `liip/LiipImagineBundle`

  </details>

- [ListenersDebugCommandBundle](https://github.com/se7enxweb/ListenersDebugCommandBundle) - A Symfony 2 console command to debug listeners.

  <details><summary>☑️ Officially Approved</summary>

  This bundle provides a simple command container:debug:listeners to allow to easyly debug listeners by provinding useful information about those defined in the app. It will fetch information about all the listeners tagged with .event_listener

  If you are using this from Symfony &lt;= 2.2, please update your composer.json file to use version=1.4.1 which is the current stable branch for Symfony 2.2.x

  If you are using this from Symfony 2.0.x, please update your deps file to use version=symfony2.0.x which is the current stable branch for Symfony 2.0.x

  Composer: `egulias/listeners-debug-command-bundle` · PHP ≥ 5.3.3 · License: MIT · PHP · Fork of `lolautruche/ListenersDebugCommandBundle`

  </details>

- [LoginByEmailBundle](https://github.com/se7enxweb/LoginByEmailBundle) - An Exponential 5 / eZ Platform bundle enabling users to login to Exponential using either username or email address.

  <details><summary>🤝 Official Community Project</summary>

  A Symfony bundle enabling users to login to Exponential using either username or email address.

  This bundle enables users to login to Exponential using their email address in addition to their username (this functionality was removed from Exponential in version 5.3). To do so, we override Exponential's UserProvider and AuthenticationProvider.

  Thanks to silver.solutions product development team for providing the information on how to do this.

  Composer: `eab/login-by-email-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/LoginByEmailBundle`

  </details>

- [LolautruchePaylineBundle](https://github.com/se7enxweb/LolautruchePaylineBundle) - Symfony integration for Payline payment system.

  <details><summary>☑️ Officially Approved</summary>

  Mandatory elements from you Payline account are: Merchant ID Access key, which you can generate in Payline admin Contract number, related to the means of payment you configured in Payline admin

  Composer: `lolautruche/payline-bundle` · PHP ^7.2.5 or ^8.0.2 · License: MIT · PHP · Fork of `lolautruche/LolautruchePaylineBundle`

  </details>

- [MasevSettingsBundle](https://github.com/se7enxweb/MasevSettingsBundle) - Masev SettingsBundle introduce a settings system into Exponential 5.x, administration is possible thanks to an interface in legacy admin.

  <details><summary>🤝 Official Community Project</summary>

  Masev SettingsBundle introduce a settings system into Exponential 5.x, administration is possible thanks to an interface in legacy admin (AngularJS powered). All settings are injected in Symfony container as a parameter.

  Composer will install the bundle to your project's vendor/masev/settings-bundle directory.

  Edit your application config file to provide connections informations to your storage and to list the bundle wich contains configurable parameters.

  In your bundle, create a file name settings.xml in the folder /Resources/config/.

  Composer: `masev/settings-bundle` · License: GPL-2.0 · JavaScript · Fork of `masev/MasevSettingsBundle`

  </details>

- [monolog-bundle](https://github.com/se7enxweb/monolog-bundle) - Symfony Monolog Bundle.

  <details><summary>☑️ Officially Approved</summary>

  The MonologBundle provides integration of the Monolog library into the Symfony framework.

  Composer: `symfony/monolog-bundle` · PHP ≥ 8.2 · License: MIT · PHP · Fork of `symfony/monolog-bundle`

  </details>

- [Nova-eZPlatform-Bundles](https://github.com/se7enxweb/Nova-eZPlatform-Bundles) - This is the Mono Repo that manages all the Ibexa (and eZ Platform) bundles provided by AlmaviaCX (former Novactive).

  <details><summary>🤝 Official Community Project</summary>

  This is the Mono Repo that manages all the Novactive Ibexa Bundles that have each an independant sub repository.

  This will install the last version of Ibexa and bundles on top of it.

  This project comes with Coding Standards and Tests. To help you contribute a Makefile is available to simplify the actions.

  Please comply with make codeclean and make tests before to push, your PR won't be merged otherwise.

  PHP ^8.3 · License: MIT · PHP · Fork of `Novactive/Nova-eZPlatform-Bundles`

  </details>

- [NovaAssetsBundler](https://github.com/se7enxweb/NovaAssetsBundler) - API for generating Webpack encore config.

  <details><summary>☑️ Officially Approved</summary>

  This package is used to generate Webpack config for Symfony projects, using Webpack Encore

  JavaScript · Fork of `Novactive/NovaAssetsBundler`

  </details>

- [NovaeZAccelerator](https://github.com/se7enxweb/NovaeZAccelerator) - Novactive eZ Accelerator is an eZ Platform bundle for performance optimizations.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  eZ Accelerator leverages Symfony Messenger and adds asynchronoucity to eZ Platform allowing many things with NO OVERHEAD and quite the opposite accelerating native actions.

  First you need to understand the Symony Messenger Component.

  Composer: `novactive/ezaccelerator` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZAccelerator`

  </details>

- [NovaeZAlgoliaSearchEngine](https://github.com/se7enxweb/NovaeZAlgoliaSearchEngine) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  Novactive eZ Algolia Search Engine is an eZ Platform bundle to provide Algolia search integration, enabling you to use the Algolia Search Engine to index the data and to search.

  If Symfony Flex did not do it already, activate the bundle in config\bundles.php file.

  The SEARCH_ENGINE environment variable should be set to algolia

  Composer: `novactive/ezalgoliasearchengine` · PHP ^7.3 · License: SEE FULL LICENSE OPTIONS IN LICENSE.md · PHP · Fork of `Novactive/NovaeZAlgoliaSearchEngine`

  </details>

- [NovaeZCloudinaryBundle](https://github.com/se7enxweb/NovaeZCloudinaryBundle) - Novactive eZ Cloudinary Bundle is an eZPlatform bundle for Images optimizations and manipulations.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  This bundle brings the power of Cloudinary in your eZ Platform project.

  For this first version, the plugin allows you to define Cloudinary Variation on top of eZ Variations. Images stay on your servers but the SRC is adapted to make Cloudinary rendering/manipulating images.

  Composer: `novactive/ezcloudinarybundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZCloudinaryBundle`

  </details>

- [NovaeZEditHelpBundle](https://github.com/se7enxweb/NovaeZEditHelpBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  Add a helper when editing or creating a Content. This helper allows you to display personalised text for the Content creation/edition.

  This bundle actually uses the eZ Content Repository to self-document the Content form!

  Add the lib to your composer.json, run composer require novactive/ezedithelpbundle to refresh dependencies.

  Composer: `novactive/ezedithelpbundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZEditHelpBundle`

  </details>

- [NovaeZEnhancedImageAssetBundle](https://github.com/se7enxweb/NovaeZEnhancedImageAssetBundle) - Provide enhanced "image" and "image asset" field for ezplatform.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  An eZPlatform bundle providing new field type with enhanced features related to image management

  This bundle provide a new enhancedimage field type which extend the ezimage field type. This field type allow the user to select a focus point on the uploaded image. Variation can then be created based on the selected focus point.

  Composer: `novactive/ezenhancedimageassetbundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaeZEnhancedImageAssetBundle`

  </details>

- [NovaeZExtraBundle](https://github.com/se7enxweb/NovaeZExtraBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  Add the lib to your composer.json, run composer require novactive/ezextrabundle to refresh dependencies.

  Then inject the bundle in the bundles.php of your application.

  public function contentTree $parentLocationId, $typeIdentifiers = (), $sortClauses = (), $limit = null, $offset = 0, $additionnalCriterion ; public function contentList $parentLocationId, $typeIdentifiers = (), $sortClauses = (), $limit = null, $offset = ...

  Composer: `novactive/ezextrabundle` · PHP above 7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZExtraBundle`

  </details>

- [NovaeZFastlyImageOptimizerBundle](https://github.com/se7enxweb/NovaeZFastlyImageOptimizerBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  Novactive eZ Fastly Image Optimizer Bundle is an eZPlatform bundle for images optimizations and manipulations.

  This bundle brings the power of Fastly Image Optimization API into your eZ Platform project.

  The plugin allows you to define Fastly Image Optimization Variations on top of eZ Variations. The image source is adapted to inject Fastly Image Optimization parameters based on your configuration.

  Composer: `novactive/ezfastlyiobundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZFastlyImageOptimizerBundle`

  </details>

- [NovaeZLdapAuthenticatorBundle](https://github.com/se7enxweb/NovaeZLdapAuthenticatorBundle) - Provide an LDAP authenticator for eZPlatform.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Add the lib to your composer.json, run composer require novactive/ezldapauthenticatorbundle to refresh dependencies.

  Then inject the bundle in the bundles.php of your application.

  Instead of connection_string you are able to set host, port, encryption and version separately. Also you can set options array that will be passed directly to the Symfony Ldap component.

  Composer: `novactive/ezldapauthenticatorbundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZLdapAuthenticatorBundle`

  </details>

- [NovaeZMailingBundle](https://github.com/se7enxweb/NovaeZMailingBundle) - Nova eZ Mailing - A Mailing/Newsletter bundle for eZ Platform.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Send eZ Contents by email based on the Mailing + Campaign configuration to a group of users (Mailing Lists)

  Novactive eZ Mailing allows you to: Send eZ Contents by email based on the Mailing + Campaign configuration to a group of users (Mailing Lists)

  Composer: `novactive/ezmailingbundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZMailingBundle`

  </details>

- [NovaeZMaintenanceBundle](https://github.com/se7enxweb/NovaeZMaintenanceBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  Add the lib to your composer.json, run composer require novactive/ezmaintenancebundle to refresh dependencies.

  Then inject the bundle in the bundles.php of your application.

  Composer: `novactive/ezmaintenancebundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaeZMaintenanceBundle`

  </details>

- [NovaeZMenuManagerBundle](https://github.com/se7enxweb/NovaeZMenuManagerBundle) - This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  <details><summary>🤝 Official Community Project</summary>

  An eZPlatform bundle to let your contributor manage their website menus.

  Menu types are defined thougth the following siteaccess aware variable

  While editing a menu, you will be able to define the following properties : name: Name of the menu root (location id): This is used to determine the menus availables when publishing a content  items: This is where you can drag&drop, remove, edit and create ...

  Composer: `novactive/ezmenumanagerbundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZMenuManagerBundle`

  </details>

- [NovaeZProtectedContentBundle](https://github.com/se7enxweb/NovaeZProtectedContentBundle) - An eZ Platform bundle that provides quick protection on Contents.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  A bundle that provides quick password protection on Contents.

  Allows you to add 1 on N password on a Content in the Admin UI.

  You can also manage this globally through the pagelayout wrapping the content block.

  Composer: `novactive/ezprotectedcontentbundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaeZProtectedContentBundle`

  </details>

- [NovaeZRssFeedBundle](https://github.com/se7enxweb/NovaeZRssFeedBundle) - A bundle used to generate RSS feeds based on ez contents.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Add the lib to your composer.json, run composer require novactive/ezrssfeedbundle to refresh dependencies.

  Then inject the bundle in the bundles.php of your application.

  A default view "rss_line" was created with an associated default template. The override rule supports all types of content items.

  Composer: `novactive/ezrssfeedbundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaeZRssFeedBundle`

  </details>

- [NovaeZSlackBundle](https://github.com/se7enxweb/NovaeZSlackBundle) - EZ Platform bundle that provides a complete Slack integration.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Novactive eZ Slack Bundle is an eZ Platform bundle that provides a complete Slack integration.

  This bundle simplify drastically the work you have to do to manage your own interactions between your eZ and your Slack workspace. (see usage to learn how to do it)

  By default, on top of those high-level features, this bundle provides interactions and commands. (see features)

  Composer: `novactive/ezslackbundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZSlackBundle`

  </details>

- [NovaeZSolrSearchExtraBundle](https://github.com/se7enxweb/NovaeZSolrSearchExtraBundle) - An eZ Platform bundle which extend the Solr search handler.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Composer: `novactive/ezsolrsearchextrabundle` · PHP ^7.3 · License: MIT · PHP · Fork of `Novactive/NovaeZSolrSearchExtraBundle`

  </details>

- [NovaeZStaticTemplatesBundle](https://github.com/se7enxweb/NovaeZStaticTemplatesBundle) - Access Twig template thanks to an auto-injected SiteAccess to simplify Front-End Development.

  <details><summary>🤝 Official Community Project</summary>

  This repository is what we call a "subtree split": a read-only copy of one directory of the main repository. It is used by Composer to allow developers to depend on specific bundles.

  Novactive eZ Static Templates bundle is an eZ Platform bundle providing an ultra easy way to access twig templates from an url.

  It uses the siteaccess and the design engine provided by eZ Platform.

  When you access a siteaccess in the siteaccess group static_group, it will take the url and show the twig template having the corresponding path.

  Composer: `novactive/ezstatictemplatesbundle` · PHP ^7.3 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaeZStaticTemplatesBundle`

  </details>

- [NovaFormBuilderBundle](https://github.com/se7enxweb/NovaFormBuilderBundle) - A bundle to create dynamic Symfony form.

  <details><summary>🤝 Official Community Project</summary>

  This bundle aims to provide a lib to help generating dynamic form in a Symfony app.

  That will install bundles web assets under a public directory and dump them to the filesystem.

  Also if the translations are not loaded at once clearing the Symfony cache folder must help.

  The first one exports the data from the old database to JSON files. The second one imports the data from JSON files to the new database. After that the dumped data is still in the JSON files inside web/var/site/storage/files/forms folder.

  Composer: `novactive/formbuilder` · PHP ^7.1 · License: MIT · PHP · Fork of `Novactive/NovaFormBuilderBundle`

  </details>

- [NtlmBundle](https://github.com/se7enxweb/NtlmBundle) - NTLM authentication provider for Symfony2, with form login failover.

  <details><summary>☑️ Officially Approved</summary>

  This bundle sets up the NTLM authentication provider for your application. If there is NTLM data provided by the browser, then the application will try and authenticate the provided username against your user provider/chain user providers

  public function registerBundles() { return array( // ... new BrowserCreative\NtlmBundle\BrowserCreativeNtlmBundle(), // ... ); }

  firewalls: secured_area: pattern: ^/ ntlm_protocol: provider: chain_provider redirect_to_login_form_on_failure: true ntlm_addresses: ( ...list of ip addresses authorized to do NTLM auth...

  Composer: `ecoad/ntlmbundle` · PHP · Fork of `kaliop-uk/NtlmBundle`

  </details>

- [OpenMagazineBundle](https://github.com/se7enxweb/OpenMagazineBundle) - Exponential 5 OpenMagazine bundle.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `opencontent/openmagazinebundle` · PHP ≥ 5.3.3 · License: GPL-2.0 · PHP · Fork of `Opencontent/OpenMagazineBundle`

  </details>

- [PageBundle](https://github.com/se7enxweb/PageBundle) - Ibexa OSS alternative to old eZ Flow extension for eZ publish.

  <details><summary>☑️ Officially Approved</summary>

  The MugoPage Field Type is based on the Ibexa Text Field Type. The information is stored internally the same way as the Ibexa Text Field Type.

  The main differences are: - The edit view hides the textarea and stores a JSON string with all the information related to layouts, zones and blocks.

  Code needs still some cleanup so we remove non necessary lines that are completely related to the Text Field Type, for example "rows"/"textRows". It is still all there for reference.

  JavaScript · Fork of `mugoweb/PageBundle`

  </details>

- [payum-redsys-bundle](https://github.com/se7enxweb/payum-redsys-bundle) - Symfony bundle to work with payum-redsys library.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `crevillo/payum-redsys-bundle` · PHP ≥ 5.3.2 · License: MIT · PHP · Fork of `crevillo/payum-redsys-bundle`

  </details>

- [PsyshBundle](https://github.com/se7enxweb/PsyshBundle) - A command line REPL bundle for Symfony using PsySH.

  <details><summary>☑️ Officially Approved</summary>

  A bundle to use the PHP REPL PsySH with Symfony. Learn more at psysh.org and check out the Interactive Debugging in PHP talk from OSCON on Presentate.

  Aside from that it's the plain old PsySH! You can also customize it to add your own variables.

  Then, enable the bundle by updating your app/AppKernel.php file to enable the bundle: (not needed on Symfony 5, bundle is automaticaly registred in config/bundles.php)

  Default variables are: - $container (the service container) - $kernel - $parameters (all container parameters) - $self (the PsySH shell itself)

  Composer: `theofidry/psysh-bundle` · PHP ≥ 8.0 · License: MIT · PHP · Fork of `theofidry/PsyshBundle`

  </details>

- [PvrEzSocialBundle](https://github.com/se7enxweb/PvrEzSocialBundle) - Publish your content on Social Networks.

  <details><summary>🤝 Official Community Project</summary>

  Composer: `dspe/pvrezsocialbundle` · PHP ≥ 5.4 · License: MIT · PHP · Fork of `dspe/PvrEzSocialBundle`

  </details>

- [SemaMinifierBundle](https://github.com/se7enxweb/SemaMinifierBundle) - This Symfony2 bundle allows you to minify html code, combine and minify JavaScript files and CSS files without Java VM.

  <details><summary>☑️ Officially Approved</summary>

  // app/AppKernel.php public function registerBundles() { $bundles = array( // ... new Sema\Bundle\MinifierBundle\SemaMinifierBundle(), ); // ... }

  You have two options for minify html: 1. onKernelResponse listener 2. Twig Extension

  Composer: `sema/minifier-bundle` · PHP ≥ 5.3.2 · License: MIT · PHP · Fork of `eab-dev/SemaMinifierBundle`

  </details>

- [SensioDistributionBundle](https://github.com/se7enxweb/SensioDistributionBundle) - Base bundle for Symfony Distributions.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/sensio-distribution-bundle` · PHP ≥ 5.3.9 · License: MIT · PHP · Fork of `sensiolabs/SensioDistributionBundle`

  </details>

- [sword-bundle](https://github.com/se7enxweb/sword-bundle) - Modern WordPress development with Symfony.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `phpsword/sword-bundle` · PHP ≥ 8.1 · License: MIT · PHP · Fork of `phpsword/sword-bundle`

  </details>

- [symfony-bundle-plugins](https://github.com/se7enxweb/symfony-bundle-plugins) - Allow Symfony bundles to have plugins.

  <details><summary>☑️ Officially Approved</summary>

  This package helps you create extensible bundles, by introducing a plugin system for bundles. Each bundle plugin can define its own services and configuration. This basically makes your bundles conform to the open/closed principle.

  First, your bundle should extend BundleWithPlugins. You need to implement the getAlias method. It should return the name of your bundle's configuration key (as it will be used in config.yml for instance).

  When a bundle plugin needs to register a compiler pass, it can do so in its build() method.

  Composer: `matthiasnoback/symfony-bundle-plugins` · PHP ≥ 5.3 · License: MIT · PHP · Fork of `matthiasnoback/symfony-bundle-plugins`

  </details>

- [TedivmStashBundle](https://github.com/se7enxweb/TedivmStashBundle) - Symfony Bundle for the Stash Caching Library.

  <details><summary>☑️ Officially Approved</summary>

  The TedivmStashBundle integrates the Stash caching library into Symfony, providing a powerful abstraction for a range of caching engines.

  (See the Stash documentation for more information on using the cache service.)

  This cache service will be registered as stash.default_cache, which will also be automatically aliased to cache.

  The cache service will automatically be configured with a Composite driver, with the drivers queried in the specified order (for example, in this example, Apc would be queried first, followed by FileSystem if that query failed.)

  Composer: `tedivm/stash-bundle` · PHP ^7 or ^8 · License: BSD-3-Clause · PHP · Fork of `tedious/TedivmStashBundle`

  </details>

- [TuteiSitemapBundle](https://github.com/se7enxweb/TuteiSitemapBundle) - Sitemap bundle for Exponential 5. Keywords: Exponential, ezpublish5, symfony2, Symfony.

  <details><summary>🤝 Official Community Project</summary>

  A simple Exponential 5 bundle providing a controller to generate an XML sitemap on the fly. It provides a human-readable stylesheet.

  Composer: `eab/tutei-sitemap-bundle` · License: GPL-2.0 · PHP · Fork of `eab-dev/TuteiSitemapBundle`

  </details>

- [UserProfilingBlockBundle](https://github.com/se7enxweb/UserProfilingBlockBundle) - The EzUserProfilingBlockBundle allow you to personalize the content of the landingpage when using eZ Platform 1.x Enterprise Edition for multiple user categories.

  <details><summary>☑️ Officially Approved</summary>

  The code in this bundle belongs to the previous work in the "ezstudio-demo-bundle" . The user profiling code is the same but now available as bundle, so that it is now possible to use this bundle in different project

  PHP · Fork of `arfaram/UserProfilingBlockBundle`

  </details>

- [webpack-encore-bundle](https://github.com/se7enxweb/webpack-encore-bundle) - Symfony integration with Webpack Encore!

  <details><summary>☑️ Officially Approved</summary>

  This bundle allows you to use the splitEntryChunks() feature from Webpack Encore by reading an entrypoints.json file and helping you render all of the dynamic script and link tags needed.

  Composer: `symfony/webpack-encore-bundle` · PHP ≥ 8.1.0 · License: MIT · PHP · Fork of `symfony/webpack-encore-bundle`

  </details>

- [wordpress-bundle](https://github.com/se7enxweb/wordpress-bundle) - Use WordPress and Symfony together using a Symfony bundle.

  <details><summary>☑️ Officially Approved</summary>

  The Symfony WordPress Backoffice Bundle is a powerful library that seamlessly combines the flexibility of Symfony, a robust PHP framework, with the user-friendliness of WordPress, a popular content management system (CMS).

  This bundle enables you to harness Symfony's structure to develop highly customized web applications while using WordPress as the backend for content management.

  When the WordPress bundle is loaded, it selectively includes the essential WordPress Core files required for utilizing WordPress functions and plugins within Symfony.

  Composer: `metabolism/wordpress-bundle` · PHP ≥ 7.1.3 · License: GPL-3.0-or-later · PHP · Fork of `metabolism/wordpress-bundle`

  </details>

- [Wordpress2Ibexa](https://github.com/se7enxweb/Wordpress2Ibexa) - This bundle import data from WordPress into ibexa. this is a Beta-version Content imported from WordPress - Catagory - post and page as child of category if they are related to category multiple location of content is ...

  <details><summary>🤝 Official Community Project</summary>

  This bundle import data from WordPress into ibexa. this is a Beta-version Content imported from WordPress - Catagory - post and page as child of category if they are related to category (multiple location of content is coming soon) - image and author as ...

  As this Bundle is now based on WP API it should be enabled on the WordPress website to make the bundle Work

  Composer: `almaviacx/wordpress-ibexa` · PHP ^7.4 or ^8.0 · License: MIT · PHP · Fork of `Novactive/Wordpress2Ibexa`

  </details>

- [xrowmetadata-bundle](https://github.com/se7enxweb/xrowmetadata-bundle) - (deprecated) Fixes custom xrow datatypes xrowMetadata for eZ5.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `xrow/xrowmetadata-bundle` · License: MIT · PHP · Fork of `xrowgmbh/xrowmetadata-bundle`

  </details>

## Symfony-side libraries

Symfony bundles and components, Doctrine, Twig, GraphQL, OpenAPI, Flysystem and other libraries that the Platform line depends on, kept installable by 7x.

- [cli](https://github.com/se7enxweb/cli) - The unified tool for managing your Platform.sh services from the command line.

  <details><summary>☑️ Officially Approved</summary>

  The Platform.sh CLI is the official command-line interface for Platform.sh. Use this tool to interact with your Platform.sh projects, and to build them locally for development purposes.

  This repository hosts the source code and releases of the new CLI.

  Use the bash installer for an automated installation, using the most preferable way for your system.

  apk add --no-cache curl curl -1sLf ' &gt; /etc/apk/keys/ curl -1sLf  &gt;&gt; /etc/apk/repositories apk update

  Smarty · Fork of `platformsh/cli`

  </details>

- [client-common](https://github.com/se7enxweb/client-common) - Se7enxweb/client-common: php-http/client-common 2.7 with its security corrections, for projects on Symfony 3.4.

  <details><summary>⏳ Status pending</summary>

  If you discover any security related issues, please contact us at . That address belongs to the original package, where the code comes from.

  Composer: `se7enxweb/client-common` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `php-http/client-common`

  </details>

- [composer-authstore-plugin](https://github.com/se7enxweb/composer-authstore-plugin) - The AuthStore plugin gives you the ability to store the credentials in a separate file. That way you do not need to enter your credentials every time you run composer.

  <details><summary>☑️ Officially Approved</summary>

  Last year I was working on a PR for Composer which up to now is not merged in master. Kudos to Manuel Lemos from phpclasses.org for pointing out that the new Plugin API of Composer might help to apply the PR without patching Composer.

  { "config": { "basic-auth": { "satis.loc": { "username": "my_username", "password": "my_password" } } } }

  { "name": "my/mywebproject", "require": { "bitexpert/composer-authstore-plugin": "" } }

  Composer: `bitexpert/composer-authstore-plugin` · License: Apache-2.0 · PHP · Fork of `lolautruche/composer-authstore-plugin`

  </details>

- [ComposerParameterHandler](https://github.com/se7enxweb/ComposerParameterHandler) - Composer script handling your ignored parameter file.

  <details><summary>✅ Officially Supported</summary>

  This tool allows you to manage your ignored parameters when running a composer install or update. It works when storing the parameters in a Yaml file under a single top-level key (named parameters by default). Other keys are copied without change.

  The app/config/parameters.yml will then be created or updated by the composer script, to match the structure of the dist file app/config/parameters.yml.dist by asking you the missing parameters.

  Composer: `se7enxweb/composer-parameter-handler` · PHP ≥ 7.4 · License: MIT · PHP · Fork of `Incenteev/ParameterHandler`

  </details>

- [doctrine-orm](https://github.com/se7enxweb/doctrine-orm) - Doctrine Object Relational Mapper (ORM).

  <details><summary>✅ Officially Supported</summary>

  Doctrine 2 is an object-relational mapper (ORM) for PHP 7.1+ that provides transparent persistence for PHP objects. It sits on top of a powerful database abstraction layer (DBAL).

  Composer: `se7enxweb/doctrine-orm` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `doctrine/orm`

  </details>

- [dspe-MyBashConfig](https://github.com/se7enxweb/dspe-MyBashConfig) - This is my .bashrc and .gitconfig file. Use it is at your own risk !

  <details><summary>☑️ Officially Approved</summary>

  Shell · Fork of `dspe/MyBashConfig`

  </details>

- [flysystem-cloudinary](https://github.com/se7enxweb/flysystem-cloudinary) - Cloudinary adapter for Flysystem.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `enl/flysystem-cloudinary` · PHP ≥ 5.4.0 · License: MIT · PHP · Fork of `Novactive/flysystem-cloudinary`

  </details>

- [FOSHttpCache](https://github.com/se7enxweb/FOSHttpCache) - Integrate your PHP application with your HTTP caching proxy.

  <details><summary>☑️ Officially Approved</summary>

  This library integrates your PHP applications with HTTP caching proxies such as Varnish. Use this library to send invalidation requests from your application to the caching proxy and to test your caching and invalidation code against a Varnish setup.

  It does this by abstracting some caching concepts and attempting to make sure these can be supported across Varnish, nginx and Symfony HttpCache.

  Composer: `friendsofsymfony/http-cache` · PHP ^8.1 · License: MIT · PHP · Fork of `FriendsOfSymfony/FOSHttpCache`

  </details>

- [githubMarkdown](https://github.com/se7enxweb/githubMarkdown) - Convert markdown to html file offline.

  <details><summary>☑️ Officially Approved</summary>

  Cli script which transform markdown to html using GitHub Flavored Markdown specifications.

  Original script comes from Docter, and update for this case.

  to the repo 3. Just place your markdown file to this directory 4. Don't forget to run

  CSS · Fork of `dspe/githubMarkdown`

  </details>

- [JMSPaymentBridge](https://github.com/se7enxweb/JMSPaymentBridge) - This bridge allows you to use jms payment plugins but in payum like way.

  <details><summary>☑️ Officially Approved</summary>

  There are set of payment bundles written by Johannes Schmitt and others, now you can reuse them inside PayumBundle.

  JMSPaymentBridge is an open source, community-driven project. Pull requests are very welcome.

  Star payum on GitHub or packagist. You may also drop a message on Twitter.

  Composer: `payum/jms-payment-bridge` · PHP ≥ 5.5.0 · License: MIT · PHP · Fork of `lolautruche/JMSPaymentBridge`

  </details>

- [KnpMenu](https://github.com/se7enxweb/KnpMenu) - Menu Library for PHP.

  <details><summary>☑️ Officially Approved</summary>

  The KnpMenu library provides object oriented menus for PHP. It is used by the KnpMenuBundle for Symfony but can now be used stand-alone.

  KnpMenu uses Composer, please checkout the composer website for more information.

  The simple following command will install knp-menu into your project. It also add a new entry in your composer.json and update the composer.lock as well.

  This way you can finally avoid writing an ugly template to show the selected item, the first and last items, submenus, ...

  Composer: `knplabs/knp-menu` · PHP ^8.0 · License: MIT · PHP · Fork of `KnpLabs/KnpMenu`

  </details>

- [mixedfeed](https://github.com/se7enxweb/mixedfeed) - A PHP library to get social networks feeds and merge them.

  <details><summary>☑️ Officially Approved</summary>

  For example, if you are using Twig, you will be able to include a sub-template for each social-platform.

  Each feed-provider which inherits from AbstractFeedProvider has access to setTtl() method in order to modify the default cache time. By default it is set for 7200 seconds, so you can adjust it to invalidate doctrine cache more or less often.

  Composer: `rezozero/mixedfeed` · License: MIT · PHP · Fork of `heliopsis/mixedfeed`

  </details>

- [NovaCollection](https://github.com/se7enxweb/NovaCollection) - Collection implementation that wraps regular PHP arrays.

  <details><summary>☑️ Officially Approved</summary>

  Because we did not find any Collection for PHP as simple as we wanted, we did ours.

  Using array functions against foreach is not an easy pick. As this library is made to manage low level actions. We wanted it to be fast, then we compared and we implemented the best choices. (have a look: PHP7.2)

  Composer: `novactive/collection` · PHP ^7.4 or ^8.0 · License: MIT · PHP · Fork of `Novactive/NovaCollection`

  </details>

- [Payum](https://github.com/se7enxweb/Payum) - PHP Payment processing library. It offers everything you need to work with payments: Credit card & offsite purchasing, subscriptions, payouts etc.

  <details><summary>☑️ Officially Approved</summary>

  Reduce Your Development Time with Payum integrating more than 50 payment services simultaneously. Payum is one of the most popular bug-free solution that has over 1 000 000 downloads already.

  Composer: `payum/payum` · PHP ^8.0 · License: MIT · PHP · Fork of `Payum/Payum`

  </details>

- [php-idml](https://github.com/se7enxweb/php-idml) - A simple class to handle file management of Adobe InDesign IDML files.

  <details><summary>☑️ Officially Approved</summary>

  A simple class to handle file management of Adobe InDesign IDML files. Keeping track of all the individual files within an .idml package is a chore. This helps a bit. (A bit.)

  This directory will not be deleted upon object destruction. (Admittedly this is not a typical use-case but happened to be how the project I was working on stored things.)

  The IDMLPackge object is essentially a file manager/server of DOMDocument objects for all the internal files. That's most of what this class does.

  Composer: `kaliop/phpidml` · PHP ≥ 5.3.2 · License: GPL-2.0 · PHP · Fork of `kaliop-uk/php-idml`

  </details>

- [PHP-Parser](https://github.com/se7enxweb/PHP-Parser) - A PHP parser written in PHP.

  <details><summary>☑️ Officially Approved</summary>

  This is a PHP parser written in PHP. Its purpose is to simplify static code analysis and manipulation.

  Documentation for version 5.x (current; for running on PHP &gt;= 7.4; for parsing PHP 7.0 to PHP 8.4, with limited support for parsing PHP 5.x).

  Documentation for version 4.x (supported; for running on PHP &gt;= 7.0; for parsing PHP 5.2 to PHP 8.3).

  Composer: `se7enxweb/php-parser` · PHP ≥ 7.4 · License: BSD-3-Clause · PHP · Fork of `nikic/PHP-Parser` · [Packagist](https://packagist.org/packages/se7enxweb/php-parser)

  </details>

- [PierSongs](https://github.com/se7enxweb/PierSongs) - Geeky drinking songs from PHP Summer Camp.

  <details><summary>☑️ Officially Approved</summary>

  This repository is a proof of what happens when 10+ geeks attending a PHP Summer Camp conference spend a night having fun and sipping Johnnie Walker on the pier in Rovinj, Croatia.

  Fork of `emodric/PierSongs`

  </details>

- [polyfill-php84](https://github.com/se7enxweb/polyfill-php84) - Symfony polyfill backporting some PHP 8.4+ features to lower PHP versions.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `symfony/polyfill-php84` · PHP ≥ 7.2 · License: MIT · PHP · Fork of `symfony/polyfill-php84`

  </details>

- [primer](https://github.com/se7enxweb/primer) - 7x Primer v1.5.0.x - The official continuation of the original Symfony v1.x Framework maintained by 7x. For general use for end user website development with PHP 8.x.

  <details><summary>✅ Officially Supported</summary>

  The Symfony 1.4 codebase reached end-of-life in November 2012. Thousands of production websites and applications continued to run on it because its architecture — convention-over-configuration, composable action-filter-view pipeline, flexible ORM integration ...

  7x Primer Framework v1.5 is the first release branch that brings this codebase fully into the PHP 8.x era.

  7x is a North American web software corporation with over 24 years of experience building and maintaining PHP web applications and content platforms.

  Composer: `se7enxweb/primer` · PHP ≥ 7.4 · License: MIT · PHP · Fork of `symfony/symfony1` · [Packagist](https://packagist.org/packages/se7enxweb/primer)

  </details>

- [psr-http-message-bridge](https://github.com/se7enxweb/psr-http-message-bridge) - 2.3 line with security fixes (replaces symfony/psr-http-message-bridge), maintained for Exponential.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/psr-http-message-bridge` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `symfony/psr-http-message-bridge`

  </details>

- [satis](https://github.com/se7enxweb/satis) - Simple static Composer repository generator - For a full private Composer repo use Private Packagist.

  <details><summary>☑️ Officially Approved</summary>

  Satis is a tool that allows PHP developers to create a private package repository for their projects' dependencies. It provides increased control over package distribution, improved security, and faster package installations, by creating a static Composer ...

  Satis requires a recent PHP version, it does not run with unsupported PHP versions. Check the composer.json file for details.

  If you choose to archive packages as part of your build, over time you can be left with useless files. With the purge command, you can delete these files.

  Composer: `composer/satis` · PHP ^8.1 · License: MIT · PHP · Fork of `composer/satis`

  </details>

- [sensiolabs-security-checker](https://github.com/se7enxweb/sensiolabs-security-checker) - PHP frontend for security.symfony.com.

  <details><summary>✅ Officially Supported</summary>

  WARNING: Don't use this piece of software anymore as the underlying web service will stop working at the end of January 2021. Instead, use the Open-Source CLI tool that does the same locally, or use the Symfony CLI tool.

  Composer: `se7enxweb/sensiolabs-security-checker` · PHP ≥ 7.1.3 · License: MIT · PHP · Fork of `sensiolabs/security-checker`

  </details>

- [serializer-pack](https://github.com/se7enxweb/serializer-pack) - A Symfony Pack for Symfony Serializer.

  <details><summary>☑️ Officially Approved</summary>

  Composer: `symfony/serializer-pack` · License: MIT · Fork of `symfony/serializer-pack`

  </details>

- [Slurpy](https://github.com/se7enxweb/Slurpy) - A PHP wrapper for the pdftk command-line tool for working with PDF.

  <details><summary>☑️ Officially Approved</summary>

  Slurpy is a PHP wrapper for the pdftk command-line tool for working with PDF. This library is largely inspired by Snappy from KnpLabs, a library for generating images or pdf from html. Some of the Slurpy code comes directly from Snappy.

  In order to use Slurpy you will have to download pdftk for either Windows, Mac OSX or Linux.

  Then proceed with the installation of pdftk if not already installed. Please refer to the pdftk website, and grab the installer or sources, depending on your system.

  Composer: `shuble/slurpy` · PHP ≥ 5.3.0 · License: MIT · PHP · Fork of `heliopsis/Slurpy`

  </details>

- [Stash](https://github.com/se7enxweb/Stash) - The place to keep your cache.

  <details><summary>☑️ Officially Approved</summary>

  Stash makes it easy to speed up your code by caching the results of expensive functions or code. Certain actions, like database queries or calls to external APIs, take a lot of time to run but tend to have the same results over short periods of time.

  Installing Stash can be done through a variety of methods, although Composer is recommended.

  Until Stash reaches a stable API with version 1.0 it is recommended that you review changes before Minor updates, although bug fixes will always be backwards compatible.

  Composer: `tedivm/stash` · PHP ^8.0 · License: BSD-3-Clause · PHP · Fork of `tedious/Stash`

  </details>

- [Sylius-Standard](https://github.com/se7enxweb/Sylius-Standard) - Open Source eCommerce Application on top of Symfony.

  <details><summary>☑️ Officially Approved</summary>

  Sylius is the first decoupled eCommerce framework based on Symfony and Doctrine. The highest quality of code, strong testing culture, built-in Agile (BDD) workflow and exceptional flexibility make it the best solution for application tailored to your business ...

  Powerful REST API allows for easy integrations and creating unique customer experience on any device.

  For more detailed instruction please visit installation chapter in our docs.

  Composer: `sylius/sylius-standard` · PHP ^8.0 · License: MIT · PHP · Fork of `Sylius/Sylius-Standard`

  </details>

- [SyliusRedsysPlugin](https://github.com/se7enxweb/SyliusRedsysPlugin) - Use Redsys Payment Gateway from Sylius.

  <details><summary>☑️ Officially Approved</summary>

  To be able to setup a plugin's database, remember to configure you database credentials in tests/Application/.env and tests/Application/.env.test.

  Composer: `crevillo/sylius-redsys-plugin` · PHP ^7.2 · License: MIT · PHP · Fork of `crevillo/SyliusRedsysPlugin`

  </details>

- [symfony-cache](https://github.com/se7enxweb/symfony-cache) - Provides extended PSR-6, PSR-16 (and tags) implementations.

  <details><summary>✅ Officially Supported</summary>

  This component provides an extended PSR-6 implementation for adding cache to your applications. It is designed to have a low overhead so that caching is fastest. It ships with a few caching adapters for the most widespread and suited to caching backends.

  Composer: `se7enxweb/symfony-cache` · PHP ^5.5.9 or ≥ 7.0.8 · License: MIT · PHP · Fork of `symfony/cache`

  </details>

- [symfony-cmf-routing](https://github.com/se7enxweb/symfony-cmf-routing) - Routing component building on the Symfony Routing component.

  <details><summary>✅ Officially Supported</summary>

  Version/Branch / Travis / Coveralls / ------ / ------ / --------- / master / !(Build Status)(travis_link) / !(Coverage Status)(coveralls_unstable_link) /

  The CMF Routing component does not need the Symfony full stack framework. It is also useful in applications not using the full Symfony framework.

  For the best integration into the Symfony full stack framework, it is recommended to use the RoutingBundle when building Symfony full stack applications.

  Pull requests are welcome. Please see our CONTRIBUTING guide.

  Composer: `se7enxweb/symfony-cmf-routing` · PHP ^7.1 or ^8.0 · License: MIT · PHP · Fork of `symfony-cmf/Routing`

  </details>

- [symfony-error-handler](https://github.com/se7enxweb/symfony-error-handler) - 7x Symfony composer package which provides tools to manage errors and ease debugging PHP code;.

  <details><summary>✅ Officially Supported</summary>

  The ErrorHandler component provides tools to manage errors and ease debugging PHP code.

  Composer: `se7enxweb/symfony-error-handler` · PHP ≥ 7.2.5 · License: MIT · PHP · Fork of `symfony/error-handler` · [Packagist](https://packagist.org/packages/se7enxweb/symfony-error-handler)

  </details>

- [symfony-mime](https://github.com/se7enxweb/symfony-mime) - Allows manipulating MIME messages.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/symfony-mime` · PHP ≥ 8.1 · License: MIT · PHP · Fork of `symfony/mime`

  </details>

- [Symfony-Upgrade-Fixer](https://github.com/se7enxweb/Symfony-Upgrade-Fixer) - Analyzes your Symfony project and tries to make it compatible with the new version of Symfony framework.

  <details><summary>☑️ Officially Approved</summary>

  Download the symfony-upgrade-fixer.phar file and store it somewhere on your computer.

  Don't forget to add this line in your .bashrc file if you want to keep this change after reboot.

  The tool is based on PHP Coding Standards Fixer and the contributing process is very similar. I see no sense in re-doing it so far.

  Composer: `umpirsky/symfony-upgrade-fixer` · PHP ≥ 5.4 · License: MIT · PHP · Fork of `umpirsky/Symfony-Upgrade-Fixer`

  </details>

- [synergy](https://github.com/se7enxweb/synergy) - 7x Synergy is the PHP Framework maintained by 7x to continue the tradition of excellence. Drop-in for symfony/symfony (same Symfony\ namespaces); Maintained lines for PHP 7.4 - 8.7 in versions 3.4, 5.4, 6.4, 7.4, 8.0 - ...

  <details><summary>✅ Officially Supported</summary>

  7x Synergy is the framework of the Exponential platform, maintained by 7x. It carries the Symfony framework forward line by line, with security fixes and support for current PHP versions, so that applications built on Symfony keep running on supported ...

  If your project requires symfony/symfony, replace that line with se7enxweb/synergy. Projects that still require se7enxweb/symfony keep installing and updating: every version published under that name stays available, and Synergy replaces it.

  Composer: `se7enxweb/synergy` · PHP ≥ 8.4.1 · License: MIT · PHP · Fork of `symfony/symfony` · [Packagist](https://packagist.org/packages/se7enxweb/synergy)

  </details>

- [Twig](https://github.com/se7enxweb/Twig) - 7x Twig, the flexible, fast, and secure template language for PHP. V2.x Compatible With PHP 8.x //.

  <details><summary>✅ Officially Supported</summary>

  Composer: `se7enxweb/twig` · PHP ≥ 7.1.3 · License: BSD-3-Clause · PHP · Fork of `twigphp/Twig` · [Packagist](https://packagist.org/packages/se7enxweb/twig)

  </details>

- [VCSLiveViewer](https://github.com/se7enxweb/VCSLiveViewer) - An example how to have a live representation of your content with Varnish Custom Statistic, d3.js and eZ Studio Demo.

  <details><summary>☑️ Officially Approved</summary>

  VCSLiveViewer is an example how to have a live representation of your content with Varnish Custom Statistic, d3.js and eZ Studio Demo.

  JavaScript · Fork of `dspe/VCSLiveViewer`

  </details>

- [wikidata](https://github.com/se7enxweb/wikidata) - A PHP client for working with Wikidata API.

  <details><summary>☑️ Officially Approved</summary>

  Wikidata provides a API for searching and retrieving data from wikidata.org.

  after that we can use one of the available methods to access the Wikidata database.

  The search() method give you a way to find Wikidata entity by it label.

  The search() method always returns Illuminate\Support\Collection class with results. This means you can use all the methods available in Laravel's Collections.

  Composer: `freearhey/wikidata` · License: MIT · PHP · Fork of `Novactive/wikidata`

  </details>

## Whole list

The [whole list](WHOLE_LIST.md) shows every public Platform repository of every 7x GitHub account as one outline per account, grouped by category and sorted by name, without pagination.

## Contributing

Contributions are welcome. Read the [contribution guidelines](contributing.md) first.

---

Copyright (C) 1998 - 2026 Exponential Foundation and 7x; All rights reserved. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is included in the file [LICENSE](LICENSE).
