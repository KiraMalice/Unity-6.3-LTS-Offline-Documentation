---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.ClearGenericBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.ClearGenericBinding.html"
source_sha256: 5991dcb28c370f2117cbb04b64e5a501df0fe0655ea932a03fb088b3cd8321c2
---

# [PlayableDirector](Playables.PlayableDirector.md).ClearGenericBinding

## Declaration

```csharp
public void ClearGenericBinding(Object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The source object in the [PlayableBinding](Playables.PlayableBinding.md). |

### Description

Clears the binding of a reference object.

Use this method to clear the binding and remove the dependency to the source object. For example, use this method to clear the binding for a Timeline track that is no longer used.
