---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-xMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-xMin.html"
source_sha256: af3b077c5dfc2a53b3ca6bdfb5d18a8149aba59717209651df03160c702dcb33
---

# [RectInt](RectInt.md).xMin

## Declaration

```csharp
public int xMin;
```

### Description

The minimum x-coordinate value of the `RectInt`. This value is inclusive.

The [RectInt.width](RectInt-width.md) is the difference between [RectInt.xMax](RectInt-xMax.md) and `xMin`. If you set a `xMin` greater than the current [RectInt.xMax](RectInt-xMax.md), then [RectInt.width](RectInt-width.md) becomes negative. [RectInt.xMax](RectInt-xMax.md) and `xMin` values are normalized prior to being returned such that `xMin` is always the smallest of the two values and `xMax` the largest. For example, a `RectInt` `r` created as `RectInt r = new RectInt(0, 0, 10, 10);` and later assigned `r.xMin = 15` returns [RectInt.width](RectInt-width.md) of -5, [RectInt.xMin](RectInt-xMin.md) of 10 and [RectInt.xMax](RectInt-xMax.md) of 15. The `xMin` value is equal to the smallest x-coordinate contained in the `RectInt`. For example, a `RectInt` spanning x-coordinates 0–3 has an `xMin` of 0.
