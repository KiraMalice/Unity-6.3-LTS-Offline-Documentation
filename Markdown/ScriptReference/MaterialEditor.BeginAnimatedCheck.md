---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.BeginAnimatedCheck.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.BeginAnimatedCheck.html"
source_sha256: 0efe804a485cb0dc5e8466e86f56bd44dc203e653a433fc39dc763e73ace2422
---

# [MaterialEditor](MaterialEditor.md).BeginAnimatedCheck

## Declaration

```csharp
public void BeginAnimatedCheck(Rect totalPosition,
MaterialProperty prop);
```

## Declaration

```csharp
public void BeginAnimatedCheck(MaterialProperty prop);
```

### Parameters

| Parameter | Description |
| --- | --- |
| totalPosition | Rectangle on the screen to use for the control, including label if applicable. |
| prop | The MaterialProperty to use for the control. |

### Description

Creates a Property wrapper, useful for making regular GUI controls work with [MaterialProperty](MaterialProperty.md).

BeginAnimatedCheck and EndAnimatedCheck automatically handle animated property color feedback and contextual menu.  
  
Additional resources: [EndAnimatedCheck](MaterialEditor.EndAnimatedCheck.md).
