---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterData-driverVersionString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterData-driverVersionString.html"
source_sha256: 6f4f0932260db2da83ebb560570785a3c252af5b7e2dc1d115a77c7ed159f2a5
---

# [VulkanDeviceFilterData](VulkanDeviceFilterData.md).driverVersionString

## Declaration

```csharp
public string driverVersionString;
```

### Description

Vulkan device driver version.

Enter the version number in either of the following formats:

- `MajorVersion.MinorVersion.PatchVersion` where `MinorVersion` and `PatchVersion` are optional. For example, `0.676.0`.
- Hexadecimal format starting with `0x` with maximum 8 digits. For example, `0x002a4000`.
