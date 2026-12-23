---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClipboardUtility-canCutGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClipboardUtility-canCutGameObject.html"
source_sha256: cf4d2ac1bf9301f7c367c466358815edeb8faffc95eaa7fb8249f078fe8925f2
---

# [ClipboardUtility](ClipboardUtility.md).canCutGameObject

## Declaration

```csharp
public static Func<GameObject,bool> canCutGameObject;
```

### Description

Optional filtering functions invoked to determine if a GameObject can be cut before any action is taken.

All registered delegates of canCutGameObject will be evaluated and must return true for a GameObject to be cut. [Selection.gameObjects](Selection-gameObjects.md) will be updated with the GameObjects that successfully passed the filtering functions.  
  
Subscribe to the [rejectedGameObjects](ClipboardUtility-rejectedGameObjects.md) event to receive a callback, providing an array of GameObjects that failed one or more of the filtering functions.
