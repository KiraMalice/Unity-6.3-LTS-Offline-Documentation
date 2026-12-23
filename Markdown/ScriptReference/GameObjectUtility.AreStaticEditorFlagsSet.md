---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.AreStaticEditorFlagsSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.AreStaticEditorFlagsSet.html"
source_sha256: edb657251d6dd92219299361a1eeab281630c8a77ff37b07ed66ed6c159ba223
---

# [GameObjectUtility](GameObjectUtility.md).AreStaticEditorFlagsSet

## Declaration

```csharp
public static bool AreStaticEditorFlagsSet(GameObject go,
StaticEditorFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject to check. |
| flags | The flags you want to check. |

### Returns

**bool**
Whether the GameObject's static flags match the flags specified.

### Description

Returns true if the passed in StaticEditorFlags are set on the GameObject specified.
