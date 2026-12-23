---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RefreshRate.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RefreshRate.Equals.html"
source_sha256: b69fc670db94f708cbd0528195f912953208e896487e0bbb42b051f2db1a35f7
---

# [RefreshRate](RefreshRate.md).Equals

## Declaration

```csharp
public bool Equals(RefreshRate other);
```

## Declaration

```csharp
public bool Equals(object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Refresh rate to compare against. |
| obj | Object to compare against. |

### Returns

**bool**
True if both refresh rates represent the same value, otherwise false.

### Description

Returns true if the refresh rates are equal.

Refresh rates are compared as ratios, so fractions that represent the same value are equal even if their numerators and denominators differ. For example, a refresh rate of 120/2 is equal to a refresh rate of 60/1.
