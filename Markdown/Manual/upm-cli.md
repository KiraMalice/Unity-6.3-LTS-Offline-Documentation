---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-cli.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-cli.html"
source_sha256: e58992cf1298cab48f2d3232ae7aae0122270d54f72c81f7459c731a59c9e265
---

# Unity Package Manager CLI workflow

Follow this workflow to prepare custom Unity packages with signatures, using the Unity Package Manager command-line interface (UPM CLI).

UPM CLI is a standalone tool that you can run from a terminal or integrate into a continuous integration (CI) pipeline. It’s useful if you create packages and want to sign them outside of the Unity Editor or without the scripting API, especially in automated environments.

UPM CLI supports the same platforms and architectures as the [Unity Editor](system-requirements.md#editor).

To prepare your packages for distribution by signing them, complete the following tasks:

1. [Install UPM CLI](#install-upm-cli)
2. [Pack and sign a package](#pack-and-sign)

## Prerequisites

Before you use UPM CLI, set up your environment as described in [UPM CLI prerequisites](upm-cli-install.md#prereqs):

- Create a service account for your Unity organization. This is a one-time setup.
- Set the service account credentials in environment variables on your local computer or CI tool.
- Copy your organization ID from the Unity Cloud Dashboard.

## Install UPM CLI

Install the UPM CLI tool on your local computer or CI environment. You need to install the tool only once, then update it each time a newer version is available.

For details, refer to [Install Unity Package Manager CLI](upm-cli-install.md).

## Pack and sign a package

Use the `upm pack` command to pack a custom package into a signed tarball (`.tgz`) file that you can distribute or publish. Run this command each time you want to create a signed package.

For details, refer to [Pack and sign a package with Unity Package Manager CLI](upm-cli-pack.md).

## Additional resources

- [Install Unity Package Manager CLI](upm-cli-install.md)
- [Pack and sign a package with Unity Package Manager CLI](upm-cli-pack.md)
- [Create a service account](https://docs.unity.com/en-us/cloud/accounts/create-service-account)
- [Introduction to package signatures](upm-signature.md)
- [Development workflow for creating custom packages](CustomPackages.md)
