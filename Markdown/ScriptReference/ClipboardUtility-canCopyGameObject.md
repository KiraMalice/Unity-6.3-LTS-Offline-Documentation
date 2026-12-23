---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClipboardUtility-canCopyGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClipboardUtility-canCopyGameObject.html"
source_sha256: 6b28cf53e3f7d5198922c2f4c4a7f5363a5bc82eee8e77f939694d40294722e8
---

# [ClipboardUtility](ClipboardUtility.md).canCopyGameObject

## Declaration

```csharp
public static Func<GameObject,bool> canCopyGameObject;
```

### Description

Optional filtering functions invoked to determine if a GameObject can be copied before any action is taken.

All registered delegates of canCopyGameObject will be evaluated and must return true for a GameObject to be copied. [Selection.gameObjects](Selection-gameObjects.md) will be updated with the GameObjects that successfully passed the filtering functions.  
  
Subscribe to the [rejectedGameObjects](ClipboardUtility-rejectedGameObjects.md) event to receive a callback, providing an array of GameObjects that failed one or more of the filtering functions.
