---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidGame.SetGameState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidGame.SetGameState.html"
source_sha256: 916ff5f5eecaae695cfaa4fec8aa684ee96ba01076821de6df681ef49b5752c0
---

# [AndroidGame](Android.AndroidGame.md).SetGameState

## Declaration

```csharp
public static void SetGameState(bool isLoading,
Android.AndroidGameState gameState);
```

## Declaration

```csharp
public static void SetGameState(bool isLoading,
Android.AndroidGameState gameState,
int label,
int quality);
```

### Parameters

| Parameter | Description |
| --- | --- |
| isLoading | Whether the game is in the loading state. |
| gameState | [AndroidGameState](Android.AndroidGameState.md) state. |
| label | Developer supplied custom value, e.g. for the current level. |
| quality | Developer supplied custom value, e.g. for the current quality level. |

### Description

Calls [setGameState()](https://developer.android.com/reference/android/app/GameManager#setGameState(android.app.GameState)) in the Android application to specify the loading status. Requires API level 33 (Android 13).

When target device does not support the required API level, no action is taken.
