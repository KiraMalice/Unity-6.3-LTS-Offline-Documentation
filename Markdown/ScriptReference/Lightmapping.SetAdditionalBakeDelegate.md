---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.SetAdditionalBakeDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.SetAdditionalBakeDelegate.html"
source_sha256: 327748ff3cbaed25df35db3bfe7577d794ebc75c202fa9bbff73806e6f2dafd8
---

# [Lightmapping](Lightmapping.md).SetAdditionalBakeDelegate

## Declaration

```csharp
public static void SetAdditionalBakeDelegate(Lightmapping.AdditionalBakeDelegate del);
```

### Description

Set a delegate that bakes additional data. This delegates must set its done parameter to true once baking is finished to unlock the baking pipeline. Must be reset by calling ResetDelegate again.
