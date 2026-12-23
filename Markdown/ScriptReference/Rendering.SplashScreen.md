---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SplashScreen.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SplashScreen.html"
source_sha256: 3aa2ff8352ec11f411cf6f53c614468481cd5787893b9089c390efb480b0cbde
---

# SplashScreen

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides an interface to the Unity splash screen.

### Static Properties

| Property | Description |
| --- | --- |
| [isFinished](Rendering.SplashScreen-isFinished.md) | Returns true once the splash screen has finished. This is once all logos have been shown for their specified duration. |

### Static Methods

| Method | Description |
| --- | --- |
| [Begin](Rendering.SplashScreen.Begin.md) | Initializes the splash screen so it is ready to begin drawing. Call this before you start calling SplashScreen.Draw. Internally this function resets the timer and prepares the logos for drawing. |
| [Draw](Rendering.SplashScreen.Draw.md) | Immediately draws the splash screen. Ensure you have called SplashScreen.Begin before you start calling this. |
| [Stop](Rendering.SplashScreen.Stop.md) | Stop the SplashScreen rendering. |
