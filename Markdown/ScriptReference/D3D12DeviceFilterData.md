---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterData.html"
source_sha256: 05d924c12687af09d1ab2909299545757bf3e998856212d74e86a4e5f22af729
---

# D3D12DeviceFilterData

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set of parameters used to define a Windows device or group of Windows devices.

Specify a list of parameters to identify an Windows device or set of Windows devices. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
 Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [deviceName](D3D12DeviceFilterData-deviceName.md) | The name of the GPU model used in the Windows device. |
| [deviceType](D3D12DeviceFilterData-deviceType.md) | Defines the type of the GPU as D3D12GraphicsDeviceType. |
| [driverVersion](D3D12DeviceFilterData-driverVersion.md) | Graphics card driver version. |
| [driverVersionComparator](D3D12DeviceFilterData-driverVersionComparator.md) | The operator to use when comparing to the driver version. |
| [featureLevel](D3D12DeviceFilterData-featureLevel.md) | The D3D12 feature level. |
| [featureLevelComparator](D3D12DeviceFilterData-featureLevelComparator.md) | The operator to use when comparing to the D3D12 feature level. |
| [graphicsMemory](D3D12DeviceFilterData-graphicsMemory.md) | The amount of video memory on the graphics card in megabytes. |
| [graphicsMemoryComparator](D3D12DeviceFilterData-graphicsMemoryComparator.md) | The operator to use when comparing to the graphics memory. |
| [processorCount](D3D12DeviceFilterData-processorCount.md) | The number of CPUs on the device. |
| [processorCountComparator](D3D12DeviceFilterData-processorCountComparator.md) | The operator to use when comparing to the processor count. |
| [vendorName](D3D12DeviceFilterData-vendorName.md) | Vendor name of the GPU hardware. |
