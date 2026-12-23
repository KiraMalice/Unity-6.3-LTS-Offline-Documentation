---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.HasUserAuthorization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.HasUserAuthorization.html"
source_sha256: 4d86e20e12bf78876efd9548dfafb7313c28ad3ae3b9b8e85dddf3300a2bbe67
---

# [Application](Application.md).HasUserAuthorization

## Declaration

```csharp
public static bool HasUserAuthorization(UserAuthorization mode);
```

### Description

Check if the user has authorized use of the webcam or microphone on iOS and WebGL.

Use this method to check the result of a previous call to [Application.RequestUserAuthorization](Application.RequestUserAuthorization.md).
On WebGL, the system asks users for consent to use these features every time the app is reloaded. On iOS, the system asks for consent only once and remembers the user’s choice. For all other platforms, this function always returns true.
