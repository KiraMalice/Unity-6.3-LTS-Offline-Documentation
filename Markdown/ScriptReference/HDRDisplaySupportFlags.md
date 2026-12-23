---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDRDisplaySupportFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDRDisplaySupportFlags.html"
source_sha256: 45d101e1f9bc29d21bdcbb33a0bcd1883ca11d443794ee8762035ec4b6bc306d
---

# HDRDisplaySupportFlags

enumeration

## Declaration

```csharp

```

### Description

A set of flags that describe the level of HDR display support available on the GPU and driver.

See [SystemInfo.hdrDisplaySupportFlags](SystemInfo-hdrDisplaySupportFlags.md) for more details.

### Properties

| Property | Description |
| --- | --- |
| [None](HDRDisplaySupportFlags.None.md) | Denotes that support for HDR displays is not available for the GPU and the driver. It doesn't indicate HDR compatibility for your monitor's display. |
| [Supported](HDRDisplaySupportFlags.Supported.md) | Denotes that support for HDR displays is available for the GPU and the driver. It doesn't indicate HDR compatibility for your monitor's display. |
| [RuntimeSwitchable](HDRDisplaySupportFlags.RuntimeSwitchable.md) | Denotes that the GPU and driver can change whether the output is performed in HDR or SDR ranges at runtime when connected to a HDR display. |
| [AutomaticTonemapping](HDRDisplaySupportFlags.AutomaticTonemapping.md) | Denotes if the GPU and driver support automatic tone mapping to HDR displays. |
