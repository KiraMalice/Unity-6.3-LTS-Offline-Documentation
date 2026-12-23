---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/frame-debugger-window-event-hierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/frame-debugger-window-event-hierarchy.html"
source_sha256: 5a71c9179e001374c9ecd467164917314755c75d4f39f0f55edaeb7ce317b442
---

# Check or find a rendering event

The Event Hierarchy panel in the [Frame Debugger window](frame-debugger-window.md) displays the sequence of rendering events that constitute the frame. The panel organizes the events into a hierarchy so you can see where each event originates from.

![The Event Hierarchy for the URP template scene.](../../uploads/Main/frame-debugger-event-hierarchy.png)


The Event Hierarchy for the URP template scene.

To view information about an event, select the event in the Event Hierarchy. When you select an event:

- The Frame Debugger displays information about the event in the [event information](frame-debugger-window-event-information.md) panel.
- Unity processes events up to and including the selected event and displays the result in the Game view.
- If there is a single GameObject associated with the event, you can double click or CTRL + click the event to highlight the GameObject in the [Hierarchy](Hierarchy.md). If the event represents a batch that contains multiple GameObjects, Unity doesn’t highlight the GameObjects.

For more information, see [Frame Debugger](FrameDebugger.md).

## Hierarchy search bar

The search bar at the top of the Event Hierarchy can filter events by name. Use it to quickly find specific events by name.
