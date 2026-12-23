---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Multiplayer.PlayMode.CurrentPlayer.ReadOnlyTags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Multiplayer.PlayMode.CurrentPlayer.ReadOnlyTags.html"
source_sha256: 747161a89d98707e6deac245c146baec54767164fe01445ce08b3f7d014c0cfd
---

**Method group is Obsolete**

# [CurrentPlayer](Unity.Multiplayer.PlayMode.CurrentPlayer.md).ReadOnlyTags

## Declaration

```csharp
Obsolete 


public static string[] ReadOnlyTags();
```

### Returns

**string[]**
Returns the array of assigned tags

### Description

Returns the tag(s) assigned to the currently running player.

```csharp
 void Update()
 {
     if (CurrentPlayer.ReadOnlyTags().Contains("YellowTeam")) {
         ...
     }
 }
```
