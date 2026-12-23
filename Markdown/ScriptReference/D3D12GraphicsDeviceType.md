---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12GraphicsDeviceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12GraphicsDeviceType.html"
source_sha256: a9b773d8d68eac2105d2561aa9a79ce60883470b3b6cd1433ef578796502d93f
---

# D3D12GraphicsDeviceType

enumeration

## Declaration

```csharp

```

### Description

Graphics device underlying backend API type.

Identifies whether the graphics device used to run D3D12 is discrete or integrated. If the type of graphics device is not relevant to the operation or usage, you can use the D3D12GraphicsDeviceType.GfxDeviceTypeDontCare value.

### Properties

| Property | Description |
| --- | --- |
| [DoNotCare](D3D12GraphicsDeviceType.DoNotCare.md) | The graphics device type is irrelevant to the usage. |
| [Discrete](D3D12GraphicsDeviceType.Discrete.md) | The graphics device is discrete. In other words, the device is a separate component from the CPU and has its own dedicated video memory. |
| [Integrated](D3D12GraphicsDeviceType.Integrated.md) | The graphics device is integrated. In other words, the device is built into the CPU and shares system memory with it. |
