---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DynamicGI-isConverged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DynamicGI-isConverged.html"
source_sha256: 20583397c2e975508347504b7a60fe903b8f4ed7a86f3bc4753de70db2e15e58
---

# [DynamicGI](DynamicGI.md).isConverged

## Declaration

```csharp
public static bool isConverged;
```

### Description

Is precomputed Enlighten Realtime Global Illumination output converged?

The GI system will process updates to lighting and update the Enlighten Realtime Global Illumination lightmaps. Updates can be triggered by Scene load, animating lights and material changes.
Can for instance be used to show a loading screen while lighting is still converging and remove the loading screen once lighting is fully converged.
