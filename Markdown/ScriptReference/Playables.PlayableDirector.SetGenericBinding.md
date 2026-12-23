---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.SetGenericBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.SetGenericBinding.html"
source_sha256: 2258908369b57251f543fceca169271c615572c143699aca7acdeed75e6eef05
---

# [PlayableDirector](Playables.PlayableDirector.md).SetGenericBinding

## Declaration

```csharp
public void SetGenericBinding(Object key,
Object value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The source object in the [PlayableBinding](Playables.PlayableBinding.md). |
| value | The object to bind to the key. |

### Description

Sets the binding of a reference object from a [PlayableBinding](Playables.PlayableBinding.md).

Use this method to associate assets to objects loaded in the scene. For example, use SetGenericBinding to bind a Timeline track to a GameObject or Component.  
  
If the value is set to null, the source object is bound to null and the dependency between the PlayableDirector and the source object is kept.
