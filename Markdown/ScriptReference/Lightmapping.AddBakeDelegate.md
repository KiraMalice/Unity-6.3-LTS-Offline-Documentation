---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.AddBakeDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.AddBakeDelegate.html"
source_sha256: 8f8e19fb1e1db2ee3bbf450fd8ec8ec08a4956280f0a9a85b9223436ea94fd51
---

# [Lightmapping](Lightmapping.md).AddBakeDelegate

## Declaration

```csharp
public static void AddBakeDelegate(Lightmapping.BakeDelegate del);
```

### Description

Set a delegate that bakes additional data. This delegate must set its done parameter to true once baking is finished to unlock the baking pipeline.
