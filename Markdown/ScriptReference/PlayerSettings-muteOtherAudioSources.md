---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-muteOtherAudioSources.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-muteOtherAudioSources.html"
source_sha256: 1be64968c61ba5deaad785ea09f9b75a84322566aae5e4e7e4026cca3bf87539
---

# [PlayerSettings](PlayerSettings.md).muteOtherAudioSources

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool muteOtherAudioSources;
```

### Description

Stops or allows audio from other applications to play in the background while your Unity application is running.

This setting is shared between iOS and Android platforms.  
  
Set this to true and your Unity application stops audio from other applications in the background, set to false and audio from background applications continues to play alongside your Unity application.  
  
Unity ignores `PlayerSettings.muteOtherAudioSources` if at least one of the following is true:

- Unity Audio is disabled. (menu: **Edit** > **Project Settings** > **Audio** > **Disable Unity Audio**)
- Unity has stripped the AudioManager from the project at build time.

AudioManager is stripped from the project if all of the following are true:

- There is no audio content in the project.
- The project uses IL2CPP.
- [Strip Engine Code](PlayerSettings-stripEngineCode.md) is enabled.

Note: Starting with Android Marshmallow (6.0), setting this to false mutes the sound of your Unity application during an incoming phone call (while the phone is ringing). If you want to have this behavior on older Android versions, you have to add the READ\_PHONE\_STATE permission to the manifest. See [the Android documentation](https://developer.android.com/guide/topics/manifest/manifest-intro.html) for more information on build manifests.
