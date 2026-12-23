---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.Setup-speakerMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.Setup-speakerMode.html"
source_sha256: 219d03ba4f8ea51e8bb5b1a3ca2610dc017cede2e125c4ee0d265d3234adf6c3
---

# [GeneratorInstance.Setup](Audio.GeneratorInstance.Setup.md).speakerMode

## Declaration

```csharp
public AudioSpeakerMode speakerMode;
```

### Description

Declare the [AudioSpeakerMode](AudioSpeakerMode.md) of this [GeneratorInstance](Audio.GeneratorInstance.md) and by extension
the number of channels this [GeneratorInstance](Audio.GeneratorInstance.md) will use.

This directly determines the size of the ChannelBuffer passed to the Process method.
