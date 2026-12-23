---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UserAuthorization.Microphone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UserAuthorization.Microphone.html"
source_sha256: c5911405803b9a553712056887254e1955e059c78974fa7dd67f3fe95e34c965
---

# [UserAuthorization](UserAuthorization.md).Microphone

## Declaration

```csharp

```

### Description

Request permission to use any audio input sources attached to the device.

Access to microphones is required especially for the following features:

- Communication between players or users in the application
- Voice commands - especially useful for accessibility
- Voice-based game mechanics- for example the loudness of the user attracts enemies
- Apps that analyze speech or noise, such as in language or karaoke apps
- Playback of user’s voice
- Voice filters

**Note**: Web doesn’t support the Microphone API. Therefore, if your application has the Web build target, the microphone permissions automatically return `false`.
