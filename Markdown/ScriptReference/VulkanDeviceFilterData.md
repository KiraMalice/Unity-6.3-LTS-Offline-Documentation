---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterData.html"
source_sha256: 4f6e63bdf7503d0007f0f1bb95971f45f588c5eedbd83624fe96d99b7668b893
---

# VulkanDeviceFilterData

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set of parameters used to define an Android device or group of Android devices.

Specify a list of parameters to identify an Android device or set of Android devices. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [androidOsVersionString](VulkanDeviceFilterData-androidOsVersionString.md) | The Android operating system version the device runs on. |
| [brandName](VulkanDeviceFilterData-brandName.md) | The manufacturer name of the Android device. |
| [deviceName](VulkanDeviceFilterData-deviceName.md) | The name of the GPU model used in the Android device. |
| [driverVersionString](VulkanDeviceFilterData-driverVersionString.md) | Vulkan device driver version. |
| [productName](VulkanDeviceFilterData-productName.md) | The product codename for the Android device. |
| [vendorName](VulkanDeviceFilterData-vendorName.md) | Vendor name of the GPU hardware used in the Android device. |
| [vulkanApiVersionString](VulkanDeviceFilterData-vulkanApiVersionString.md) | Vulkan API version. |
