---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.DirectorUpdateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.DirectorUpdateMode.html"
source_sha256: 0fd614bdc17c5b7e15ba158fb3a9199701a1d795ed134d7cb5ffe87d8e5ad3dd
---

# DirectorUpdateMode

enumeration

## Declaration

```csharp

```

### Description

Defines what time source is used to update a Director graph.

### Properties

| Property | Description |
| --- | --- |
| [DSPClock](Playables.DirectorUpdateMode.DSPClock.md) | Update is based on DSP (Digital Sound Processing) clock. Use this for graphs that need to be synchronized with Audio. |
| [GameTime](Playables.DirectorUpdateMode.GameTime.md) | Update is based on Time.time. Use this for graphs that need to be synchronized on gameplay, and that need to be paused when the game is paused. |
| [UnscaledGameTime](Playables.DirectorUpdateMode.UnscaledGameTime.md) | Update is based on Time.unscaledTime. Use this for graphs that need to be updated even when gameplay is paused. Example: Menus transitions need to be updated even when the game is paused. |
| [Manual](Playables.DirectorUpdateMode.Manual.md) | Update mode is manual. You need to manually call PlayableGraph.Evaluate with your own deltaTime. This can be useful for graphs that are completely disconnected from the rest of the game. For example, localized bullet time. |
