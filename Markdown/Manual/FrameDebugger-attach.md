---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/FrameDebugger-attach.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/FrameDebugger-attach.html"
source_sha256: a55aa832faa2faee8d086074c386a4d0cc2bddc7cf716bd451f45ae5f09dda37
---

# Attach the Frame Debugger to a built project

You can change the Frame Debugger’s target process to attach the Frame Debugger to a built Unity Player. To be compatible with the Frame Debugger, the Unity Player must:

- Use the **Development Build** [Build Setting](BuildSettings.md).
- Support multithreaded rendering. Every Unity platform except Web supports this.
- For desktop platforms, use the **Run In Background** [Player Setting](class-PlayerSettings.md). Otherwise, when you focus the Frame Debugger window in the Unity Editor, the Unity Player loses focus and doesn’t reflect any rendering changes.

If the Unity Player fulfills the above requirements, when you next [debug a frame](FrameDebugger-debug.md), you can attach the Frame Debugger to the Unity Player.
