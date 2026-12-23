---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterLists-d3D12DeviceDenyFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterLists-d3D12DeviceDenyFilters.html"
source_sha256: e23bb729237e4c1ce375ce4f6c8778776c29fabf46325362224193615932f9db
---

# [D3D12DeviceFilterLists](D3D12DeviceFilterLists.md).d3D12DeviceDenyFilters

## Declaration

```csharp
public D3D12DeviceFilterData[] d3D12DeviceDenyFilters;
```

### Description

Specifies a list of [D3D12DeviceFilterData](D3D12DeviceFilterData.md) parameters to restrict Windows devices from using D3D12 API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [D3D12DeviceFilterData](D3D12DeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device is restricted from using D3D12 if its [D3D12DeviceFilterData.driverVersion](D3D12DeviceFilterData-driverVersion.md), [D3D12DeviceFilterData.featureLevel](D3D12DeviceFilterData-featureLevel.md), [D3D12DeviceFilterData.graphicsMemory](D3D12DeviceFilterData-graphicsMemory.md), and [D3D12DeviceFilterData.processorCount](D3D12DeviceFilterData-processorCount.md) values compared with the corresponding comparison operators to the the specified filter values, and it meets the other specified filter values.  
  
 If you enter the same values in the D3D12DeviceFilterLists.d3D12AllowFilterList and `D3D12DeviceFilterLists.d3D12DenyFilterList` lists, Unity ignores the filter.
