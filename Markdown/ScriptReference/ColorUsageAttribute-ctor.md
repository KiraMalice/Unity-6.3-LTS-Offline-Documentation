---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ColorUsageAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ColorUsageAttribute-ctor.html"
source_sha256: 2cd29db18d3ec27c5f7b0c57da4bcb0b9a110f56941e0b05bbe364327ebca092
---

# ColorUsageAttribute Constructor

## Declaration

```csharp
public ColorUsageAttribute(bool showAlpha);
```

## Declaration

```csharp
public ColorUsageAttribute(bool showAlpha,
bool hdr);
```

## Declaration

```csharp
Obsolete 


public ColorUsageAttribute(bool showAlpha,
bool hdr,
float minBrightness,
float maxBrightness,
float minExposureValue,
float maxExposureValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| showAlpha | If false then the alpha channel info is hidden both in the ColorField and in the Color Picker. |
| hdr | Set to true if the color should be treated as a HDR color (default value: false). |
| minBrightness | Minimum allowed HDR color component value when using the HDR Color Picker (default value: 0). |
| maxBrightness | Maximum allowed HDR color component value when using the HDR Color Picker (default value: 8). |
| minExposureValue | Minimum exposure value allowed in the HDR Color Picker (default value: 1/8 = 0.125). |
| maxExposureValue | Maximum exposure value allowed in the HDR Color Picker (default value: 3). |

### Description

Attribute for Color fields. Used for configuring the GUI for the color.
