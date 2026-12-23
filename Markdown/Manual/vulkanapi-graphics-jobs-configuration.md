---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/vulkanapi-graphics-jobs-configuration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/vulkanapi-graphics-jobs-configuration.html"
source_sha256: e316d1a2e391699dad631aea99d3e29d5068f32d75071e19b43f41560cb16030
---

# Vulkan API and graphics jobs mode configuration

Certain Android devices that use the Vulkan graphics API might not run Unity applications optimally or support specific graphics jobs modes. You can use a **Vulkan Device Filtering Asset** to overcome these constraints.

| **Topic** | **Description** |
| --- | --- |
| [Introduction to Vulkan Device Filtering Asset](introduction-vulkan-device-filtering-asset.md) | Overview of the Vulkan Device Filtering asset and the filter lists it includes. |
| [Create a Vulkan Device Filtering Asset](create-vulkan-device-filtering-asset.md) | Create a Vulkan Device Filtering Asset in the Unity Editor to configure Vulkan API usage and graphics jobs modes for Android devices. |
| [Configure Vulkan API usage](allow-deny-vulkan-usage.md) | Use the **Allow and Deny Filter Lists** to specify which Android devices can run your Unity application with the Vulkan API. |
| [Configure graphics jobs mode on Vulkan](configure-graphics-jobs-mode.md) | Use the **Preferred Graphics Jobs Filter List** to define graphics jobs modes for specific Android devices based on their specifications. |
| [Import legacy Allow and Deny Filter List values](import-legacy-filter-list-values.md) | Import the legacy **Allow and Deny Filter List** values of the existing project into the Vulkan Device Filtering Asset. |
| [Vulkan Device Filtering Asset reference](vulkan-device-filter-list-asset-reference.md) | Reference documentation for the **Vulkan Device Filtering Asset**. |
