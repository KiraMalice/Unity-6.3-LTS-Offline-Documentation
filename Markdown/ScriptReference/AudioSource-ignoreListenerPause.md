---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-ignoreListenerPause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-ignoreListenerPause.html"
source_sha256: bde26e963f71a405d5ff85303163a3b7fbd6900b4f05f8f4e1c26cd7e388031e
---

# [AudioSource](AudioSource.md).ignoreListenerPause

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool ignoreListenerPause;
```

### Description

Allows AudioSource to play even though `AudioListener.pause` is set to true. This is useful for the menu element sounds or background music in pause menus.

This property can only be set via the script and is not serialized.
