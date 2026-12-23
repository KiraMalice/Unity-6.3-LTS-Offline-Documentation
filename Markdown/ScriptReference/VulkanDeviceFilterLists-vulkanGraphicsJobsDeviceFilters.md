---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterLists-vulkanGraphicsJobsDeviceFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterLists-vulkanGraphicsJobsDeviceFilters.html"
source_sha256: 69484dfc6c858ba51c479b3dcd5d3352c2b45a1a88d623725fa3ef3768c76c4a
---

# [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md).vulkanGraphicsJobsDeviceFilters

## Declaration

```csharp
public VulkanGraphicsJobsDeviceFilterData[] vulkanGraphicsJobsDeviceFilters;
```

### Description

Specifies a list of [VulkanGraphicsJobsDeviceFilterData](VulkanGraphicsJobsDeviceFilterData.md) parameters to indicate which Graphics Jobs mode the Android device should use running Unity applications with the Vulkan API. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [VulkanDeviceFilterData](VulkanDeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device will use the selected Graphics Jobs mode if the filter passes.  
  
The first passing filter selects the Graphics Jobs mode.
