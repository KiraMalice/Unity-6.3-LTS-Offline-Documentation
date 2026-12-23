---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/create-vulkan-device-filtering-asset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/create-vulkan-device-filtering-asset.html"
source_sha256: dd5aa7d6c279d27c4b79ea13ac40d20a6397c2da09c00f7701a2fc9a9a74da60
---

# Create a Vulkan Device Filtering Asset

To create a Vulkan Device Filtering asset:

1. In your Unity project, navigate to the main menu.
2. Select **Assets** > **Create** > **Vulkan Settings** > **Device Filter**.

Unity creates the Vulkan Device Filtering Asset in the **Assets** folder with the file extension `.vulkandevicefilter`.

Each asset displays three filter lists in the **Inspector** window: **Allow Filter List**, **Deny Filter List**, and **Preferred Graphics Jobs Filter List**. The **Deny Filter List** includes Android device specifications that Unity restricts by default from using the Vulkan API. If your application performs better with these device specifications, you can override those by removing from the list.

## Additional resources

- [Introduction to Vulkan Device Filtering Asset](introduction-vulkan-device-filtering-asset.md)
- [Configure Vulkan API usage](allow-deny-vulkan-usage.md)
- [Configure graphics jobs mode on Vulkan](configure-graphics-jobs-mode.md)
