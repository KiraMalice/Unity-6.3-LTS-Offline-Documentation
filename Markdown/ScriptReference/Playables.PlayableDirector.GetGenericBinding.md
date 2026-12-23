---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.GetGenericBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.GetGenericBinding.html"
source_sha256: f3612305a83dcba0cf2b839518f87588d6daf5bd47356bfd357aa9d487bc5211
---

# [PlayableDirector](Playables.PlayableDirector.md).GetGenericBinding

## Declaration

```csharp
public Object GetGenericBinding(Object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The object that acts as a key. |

### Description

Returns a binding to a reference object.

In Timeline this is the track to bind an object to. This typically corresponds to the [PlayableBinding.sourceObject](Playables.PlayableBinding-sourceObject.md) in the PlayableAsset.
