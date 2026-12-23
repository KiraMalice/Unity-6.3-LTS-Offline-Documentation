---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidGame.GameMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidGame.GameMode.html"
source_sha256: 39dccb4d47adfae85bf0f68c8c69a2603bfd820ba9fdd9cfdccf93829a06542e
---

# [AndroidGame](Android.AndroidGame.md).GameMode

## Declaration

```csharp
public static Android.AndroidGameMode GameMode;
```

### Description

Calls [getGameMode()](https://developer.android.com/reference/android/app/GameManager#getGameMode()) in the Android application to retrieve the user selected game mode for the application and returns [AndroidGameMode](Android.AndroidGameMode.md). Requires API level 31 (Android 12). (Read Only)

When target device does not support the required API level, [AndroidGameMode.Unsupported](Android.AndroidGameMode.Unsupported.md) is returned (value of 0).
