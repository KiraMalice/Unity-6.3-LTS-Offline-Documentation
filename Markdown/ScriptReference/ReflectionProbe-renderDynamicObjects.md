---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-renderDynamicObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-renderDynamicObjects.html"
source_sha256: ee12c3c037d9382818bb23a297928e66f3f05820497c4b7e3601017dc99a63ad
---

# [ReflectionProbe](ReflectionProbe.md).renderDynamicObjects

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public bool renderDynamicObjects;
```

### Description

Specifies whether Unity should render non-static GameObjects into the Reflection Probe. If you set this to `true`, Unity renders non-static GameObjects into the Reflection Probe. If you set this to `false`, Unity does not render non-static GameObjects into the Reflection Probe. Unity only takes this property into account if the Reflection Probe's **Type** is **Custom**.
