---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-application-entries-activity-requirements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-application-entries-activity-requirements.html"
source_sha256: cb2b4667d2f2a6abf60b2159d5eb62530a594ad619b106d54d25bd64b80bfa9c
---

# Activity requirements and compatibility

Activity was originally the only application entry point that Unity supported. As a result, it’s highly stable across most scenarios and is compatible with the majority of Unity features.

## Plug-in compatibility

If you use Activity, your application player loop runs on a Java thread. This means that you can call Java APIs like [`myLooper`](https://developer.android.com/reference/android/os/Looper#myLooper()) from plug-ins.

## Frame synchronization with the Choreographer

If you use Activity, Unity uses the Android Java [`Choreographer`](https://developer.android.com/reference/android/view/Choreographer). This helps you to understand how frame synchronization occurs in your application.

## Additional resources

- [The GameActivity application entry point](android-application-entries-game-activity.md)
- [Extend the default Unity activity](AndroidUnityPlayerActivity.md)
