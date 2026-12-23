---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resolution.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resolution.Equals.html"
source_sha256: ab7ece467c7b761bf9e456febcb2ad9a517c4134707c63696c6aa325c947b597
---

# [Resolution](Resolution.md).Equals

## Declaration

```csharp
public bool Equals(Resolution other);
```

## Declaration

```csharp
public bool Equals(object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Resolution to compare against. |
| obj | Object to compare against. |

### Returns

**bool**
True if the width, height, and refresh rate of both resolutions are equal, otherwise false.

### Description

Returns true if the resolutions are equal.

Refresh rates are compared as ratios, so fractions that represent the same value are equal even if their numerators and denominators differ. For more information, refer to [RefreshRate.Equals](RefreshRate.Equals.md).
