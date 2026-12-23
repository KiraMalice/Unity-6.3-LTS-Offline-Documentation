---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterData-deviceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterData-deviceType.html"
source_sha256: 3d4951cadc206da8eb36bf875161648f8d0960be4aa6604827a658b79275a1b6
---

# [D3D12DeviceFilterData](D3D12DeviceFilterData.md).deviceType

## Declaration

```csharp
public D3D12GraphicsDeviceType deviceType;
```

### Description

Defines the type of the GPU as [D3D12GraphicsDeviceType](D3D12GraphicsDeviceType.md).

Select `Discrete`, `Integrated` or `DontCare` as the type of GPU to apply the filter to. For example, `Integrated`.  
  
 **Note**: Seleting `DontCare` means that the device type does not affect the filter.
