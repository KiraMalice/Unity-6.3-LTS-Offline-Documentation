---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterLists-vulkanDeviceAllowFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterLists-vulkanDeviceAllowFilters.html"
source_sha256: e46b17eff3968a705af0e9f4bd220fba685af3ded13a60357d4ec79cbef7c60e
---

# [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md).vulkanDeviceAllowFilters

## Declaration

```csharp
public VulkanDeviceFilterData[] vulkanDeviceAllowFilters;
```

### Description

Specifies a list of [VulkanDeviceFilterData](VulkanDeviceFilterData.md) parameters to allow Android devices to always use Vulkan API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [VulkanDeviceFilterData](VulkanDeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device is allowed to use Vulkan if its [VulkanDeviceFilterData.vulkanApiVersionString](VulkanDeviceFilterData-vulkanApiVersionString.md) and [VulkanDeviceFilterData.driverVersionString](VulkanDeviceFilterData-driverVersionString.md) values are greater than or equal to the specified filter values, and it meets the other specified filter values.  
  
If you enter the same values in the `VulkanDeviceFilterData.vulkanDeviceAllowFilters` and VulkanDeviceFilterData.vulkanDeviceDenyFilters lists, Unity ignores the filter.
