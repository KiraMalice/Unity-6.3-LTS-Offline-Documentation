---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.DirectorUpdateMode.Manual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.DirectorUpdateMode.Manual.html"
source_sha256: e79d83c350d570dda21ecc1819c5f225430d2176a356c5282a1ba503df07c61d
---

# [DirectorUpdateMode](Playables.DirectorUpdateMode.md).Manual

## Declaration

```csharp

```

### Description

Update mode is manual. You need to manually call [PlayableGraph.Evaluate](Playables.PlayableGraph.Evaluate.md) with your own deltaTime. This can be useful for graphs that are completely disconnected from the rest of the game. For example, localized bullet time.
