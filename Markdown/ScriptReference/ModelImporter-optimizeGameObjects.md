---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-optimizeGameObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-optimizeGameObjects.html"
source_sha256: 65974627706c3c001e926e38d4484eea6e21cbea5ca645e6838a0b7d6b11ee9f
---

# [ModelImporter](ModelImporter.md).optimizeGameObjects

## Declaration

```csharp
public bool optimizeGameObjects;
```

### Description

Animation optimization setting.

In the GameObjects hierarchy of a character, the GameObjects which only contain Transform component, will be optimized out unless they are specified in [extraExposedTransformPaths](ModelImporter-extraExposedTransformPaths.md) for better CPU performance. The remaining GameObjects hierarchy will be flattened.
