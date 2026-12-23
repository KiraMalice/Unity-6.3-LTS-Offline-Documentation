---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time.html"
source_sha256: dd18e3b6f99aaaff0ab13e84514d0c8b32353bc6964dc56df4a3abb03115b8ed
---

# Time

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides an interface to get time information from Unity.

For more information, see the following pages in the User Manual:

- [Time and Framerate Management](../Manual/managing-time-and-frame-rate.md)
- [Order of execution for event functions](../Manual/execution-order.md).

### Static Properties

| Property | Description |
| --- | --- |
| [captureDeltaTime](Time-captureDeltaTime.md) | Slows your application’s playback time to allow Unity to save screenshots in between frames. |
| [captureDeltaTimeRational](Time-captureDeltaTimeRational.md) | Slows your application’s playback time to allow Unity to save screenshots in between frames. |
| [captureFramerate](Time-captureFramerate.md) | The reciprocal of Time.captureDeltaTime. |
| [deltaTime](Time-deltaTime.md) | The interval in seconds from the last frame to the current one (Read Only). |
| [fixedDeltaTime](Time-fixedDeltaTime.md) | The interval in seconds of in-game time at which physics and other fixed frame rate updates (like MonoBehaviour's MonoBehaviour.FixedUpdate) are performed. |
| [fixedTime](Time-fixedTime.md) | The time at which the last MonoBehaviour.FixedUpdate started in seconds since the start of the game (Read Only). |
| [fixedTimeAsDouble](Time-fixedTimeAsDouble.md) | The double-precision time at which the last MonoBehaviour.FixedUpdate started in seconds since the start of the game (Read Only). |
| [fixedUnscaledDeltaTime](Time-fixedUnscaledDeltaTime.md) | The interval in seconds of timeScale-independent ("real") time at which physics and other fixed frame rate updates (like MonoBehaviour's MonoBehaviour.FixedUpdate) are performed.(Read Only). |
| [fixedUnscaledTime](Time-fixedUnscaledTime.md) | The timeScale-independent time at the beginning of the last MonoBehaviour.FixedUpdate phase (Read Only). This is the time in seconds since the start of the game. |
| [fixedUnscaledTimeAsDouble](Time-fixedUnscaledTimeAsDouble.md) | The double precision timeScale-independent time at the beginning of the last MonoBehaviour.FixedUpdate (Read Only). This is the time in seconds since the start of the game. |
| [frameCount](Time-frameCount.md) | The total number of frames since the start of the game (Read Only). |
| [inFixedTimeStep](Time-inFixedTimeStep.md) | Returns true if called inside a fixed time step callback (like MonoBehaviour's MonoBehaviour.FixedUpdate), otherwise returns false (Read Only). |
| [maximumDeltaTime](Time-maximumDeltaTime.md) | The maximum value of Time.deltaTime in any given frame. This is a time in seconds that limits the increase of Time.time between two frames. |
| [maximumParticleDeltaTime](Time-maximumParticleDeltaTime.md) | The maximum time a frame can spend on particle updates. If the frame takes longer than this, then updates are split into multiple smaller updates. |
| [realtimeSinceStartup](Time-realtimeSinceStartup.md) | The real time in seconds since the game started (Read Only). |
| [realtimeSinceStartupAsDouble](Time-realtimeSinceStartupAsDouble.md) | The real time in seconds since the game started (Read Only). Double precision version of Time.realtimeSinceStartup. |
| [smoothDeltaTime](Time-smoothDeltaTime.md) | A smoothed out Time.deltaTime (Read Only). |
| [time](Time-time.md) | The time at the beginning of the current frame in seconds since the start of the application (Read Only). |
| [timeAsDouble](Time-timeAsDouble.md) | The double precision time at the beginning of this frame (Read Only). This is the time in seconds since the start of the game. |
| [timeAsRational](Time-timeAsRational.md) | The time this frame has started (Read Only). This is the time in seconds since the start of the game represented as a RationalTime. |
| [timeScale](Time-timeScale.md) | The rate at which in-game time passes relative to real time. |
| [timeSinceLevelLoad](Time-timeSinceLevelLoad.md) | The time in seconds since the last non-additive scene finished loading (Read Only). |
| [timeSinceLevelLoadAsDouble](Time-timeSinceLevelLoadAsDouble.md) | The double precision time in seconds since the last non-additive scene finished loading (Read Only). |
| [unscaledDeltaTime](Time-unscaledDeltaTime.md) | The timeScale-independent interval in seconds from the last frame to the current one (Read Only). |
| [unscaledTime](Time-unscaledTime.md) | The timeScale-independent time for this frame (Read Only). This is the time in seconds since the start of the game. |
| [unscaledTimeAsDouble](Time-unscaledTimeAsDouble.md) | The double precision timeScale-independent time for this frame (Read Only). This is the time in seconds since the start of the game. |
