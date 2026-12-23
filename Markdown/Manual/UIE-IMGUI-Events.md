---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/UIE-IMGUI-Events.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/UIE-IMGUI-Events.html"
source_sha256: fcfc1bed0a2b373e1e5ca20f11bb7d07047b4c2b038245b897bba1746dd44d79
---

# IMGUI events

The IMGUI event family refers to IMGUI events that directly affect the Unity Editor, and are Editor-only events.

UI Toolkit receives its events from the IMGUI events in the Editor. If there are IMGUI events that don’t fit into other event types, they fall under the IMGUI event family. Currently, IMGUI events support mouse and keyboard inputs tailored for the Unity Editor. UI Toolkit runtime panels might receive events that don’t originate from IMGUI.

The following table describes the IMGUI event and its propagation phases:

| **Event** | **Description** | **Trickles down** | **Bubbles up** | **Cancellable** |
| --- | --- | --- | --- | --- |
| [IMGUIEvent](../ScriptReference/UIElements.IMGUIEvent.md) | Sent to encapsulate IMGUI-specific events. | **Yes** | **Yes** | **Yes** |

## Event list

### IMGUIEvent

Event used to encapsulate IMGUI-specific events.
