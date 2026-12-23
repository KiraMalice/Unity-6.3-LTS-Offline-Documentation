---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Multiplayer.PlayMode.CurrentPlayer.Tags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Multiplayer.PlayMode.CurrentPlayer.Tags.html"
source_sha256: d8be8bbc629bfb03b4415f1d941936346be38b61333348efacc6bcb321663330
---

# [CurrentPlayer](Unity.Multiplayer.PlayMode.CurrentPlayer.md).Tags

## Declaration

```csharp
public static IReadOnlyList<string> Tags;
```

### Returns

**IReadOnlyList<string>**
Returns the array of assigned tags

### Description

Returns the tag(s) assigned to the currently running player.
This property is read-only and should be used to access the tags without modifying them.

```csharp
 void Update()
 {
     if (CurrentPlayer.Tags.Contains("YellowTeam")) {
         ...
     }
 }
```
