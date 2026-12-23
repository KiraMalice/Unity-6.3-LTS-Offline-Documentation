---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidGameState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidGameState.html"
source_sha256: 5ff4baca5b7851e8ba2e5d0f271f8e8f97e07209303c9c4be2e65457c0761231
---

# AndroidGameState

enumeration

## Declaration

```csharp

```

### Description

Options for the available [game states](https://developer.android.com/reference/android/app/GameState#constants_1) that you can pass to [AndroidGame.SetGameState](Android.AndroidGame.SetGameState.md) or you can set as a current game state mode to be used for [Automated game state hinting in Unity](../Manual/android-game-state-hinting.md) using [AndroidGame.Automatic.SetGameState](Android.AndroidGame.Automatic.SetGameState.md) method.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](Android.AndroidGameState.Unknown.md) | Unknown refers to the default game state. |
| [None](Android.AndroidGameState.None.md) | None indicates that the game is not in active play. |
| [GamePlayInterruptible](Android.AndroidGameState.GamePlayInterruptible.md) | Interruptible game state, which indicates that the game is in active, but interruptible, gameplay. |
| [GamePlayUninterruptible](Android.AndroidGameState.GamePlayUninterruptible.md) | Uninterruptible game state, which indicates that the game is in active user play mode, which is real-time and cannot be interrupted |
| [Content](Android.AndroidGameState.Content.md) | Content game state, which indicates that the current content shown is not gameplay related. |
