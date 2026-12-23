---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SRPBatcher-Profile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher-Profile.html"
source_sha256: b121448776426d70746df94e34483b02897df188b7e6fd65e604120d7f4ea6e6
---

# Troubleshoot the SRP Batcher in URP

You can check the status of SRP batches in the [Frame Debugger](FrameDebugger.md) window. Each SRP Batch displays how many draw calls Unity used, which keywords Unity attached to the shader, and the reason why Unity didn’t batch that draw call with the previous one.

To check the status of SRP Batcher batches:

1. In the Editor, open the Frame Debugger (menu: **Window** > **Analysis** > **Frame Debugger**).
2. In the Frame Debugger, go to **Render Camera** > **Render Opaques**.
3. Expand the **RenderLoopNewBatcher. Draw** list.
4. Select on the **SRP Batch** you want to inspect.

In the example below, the reason is: **Nodes have different shaders**. This means that the shader for that SRP batch is different to the one in the previous SRP batch. Because the SRP Batcher used a different shader, the SRP Batcher created a new batch. If several SRP batches have a low number of draw calls, it often means the project uses too many shader variants.

![In the Frame Debugger window, you can find details about individual SRP batches, including why the SRP Batcher created a new SRP batch instead of continuing the existing one.](../../uploads/Main/SRP_Batcher_batch_information.png)


In the Frame Debugger window, you can find details about individual SRP batches, including why the SRP Batcher created a new SRP batch instead of continuing the existing one.

If you write your own Scriptable Render Pipeline, instead of using either the Universal Render Pipeline or the High Definition Render Pipeline, try to write a generic multi-purpose shader with a minimal number of keywords. This is optimal because you can use as many material properties as you want.
