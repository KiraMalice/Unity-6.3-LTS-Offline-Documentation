---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaRational-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaRational-ctor.html"
source_sha256: 425c643e29dd1a8bcf1cf345a25ab3e6b4980b2800252f6d21313c07b244151f
---

# MediaRational Constructor

## Declaration

```csharp
public MediaRational(int numerator);
```

## Declaration

```csharp
public MediaRational(int numerator,
int denominator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| numerator | Numerator of the rational number. |
| denominator | Denominator of the rational number. |

### Description

Constructs a rational number. The version that omits the denominator sets it to 1.

Rationals created with constructors produce a normalized value. For example, passing in 2 and 4 results in the rational having 1 and 2 for its numerator and denominator, respectively.
