---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.Play.html"
source_sha256: beaac5373d1e6c82f09d1da4c5c3e808dbb073d9c148a5b22d0fcd63a38f8409
---

# [PlayableDirector](Playables.PlayableDirector.md).Play

## Declaration

```csharp
public void Play(Playables.PlayableAsset asset,
Playables.DirectorWrapMode mode);
```

## Declaration

```csharp
public void Play(Playables.PlayableAsset asset);
```

## Declaration

```csharp
public void Play();
```

### Parameters

| Parameter | Description |
| --- | --- |
| asset | An asset to instantiate a playable from. |
| mode | What to do when the time passes the duration of the playable. |

### Description

Instatiates a [Playable](Playables.Playable.md) using the provided [PlayableAsset](Playables.PlayableAsset.md) and starts playback.
