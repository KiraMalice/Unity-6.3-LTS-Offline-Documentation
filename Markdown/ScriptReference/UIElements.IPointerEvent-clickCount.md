---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPointerEvent-clickCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPointerEvent-clickCount.html"
source_sha256: 1ff652deec0a1da3ef18103db5c1bb2250fe86b5bb08d1f69ab7baa42d7d7418
---

# [IPointerEvent](UIElements.IPointerEvent.md).clickCount

## Declaration

```csharp
public int clickCount;
```

### Description

Gets the number of consecutive times a down-up sequence was executed in a short amount of time
with the same pointer ID and button.

There are two different formulas used to determine the value for clickCount.  
  
 If the event is a [ClickEvent](UIElements.ClickEvent.md), a special data structure tracks
click counts for each pointer ID, and will use that click count when initializing the next click event:  
  
- clickCount is incremented on [PointerDownEvent](UIElements.PointerDownEvent.md).
- Time is measured between consecutive [PointerDownEvent](UIElements.PointerDownEvent.md)s.
- The time limit is 0.5 seconds by default but can vary on some platforms.
- clickCount is reset whenever an event with a different pointer ID or button than the previous one is sent.
- clickCount is reset on [PointerDownEvent](UIElements.PointerDownEvent.md) if its target is not the same as the previous
[PointerDownEvent](UIElements.PointerDownEvent.md).  
  
 If the event is not a [ClickEvent](UIElements.ClickEvent.md), the value for clickCount does not follow a strict
formula, but rather it is determined by the active input framework and platform conventions.
The amount of time allowed and whether that time is measured between consecutive
[PointerDownEvent](UIElements.PointerDownEvent.md)s or between a [PointerUpEvent](UIElements.PointerUpEvent.md) and the next
[PointerDownEvent](UIElements.PointerDownEvent.md) varies.  
  
 To remain consistent in your code, don't depend on clickCount for other events than
[ClickEvent](UIElements.ClickEvent.md) if possible. We recommend keeping track of click counts manually by
registering callbacks to [PointerDownEvent](UIElements.PointerDownEvent.md) and [PointerUpEvent](UIElements.PointerUpEvent.md) on the
[IPanel.visualTree](UIElements.IPanel-visualTree.md) using the [TrickleDown.TrickleDown](UIElements.TrickleDown.TrickleDown.md) phase to monitor all
incoming Panel events. The code below shows an example implementation.

```csharp
using UnityEngine;
using UnityEngine.UIElements;

public class ClickCountMonitor
{
    public int ClickCount { get; private set; }

    private float doubleClickTime;
    private int lastPointerId = -1;
    private int lastButton;
    private IEventHandler lastTarget;
    private float lastTime;
 
    public ClickCountMonitor(IPanel panel, float doubleClickTime = 0.5f)
    {
        this.doubleClickTime = doubleClickTime;
 
        panel.visualTree.RegisterCallback<PointerDownEvent>(e =>
        {
            CheckResetConditions(e);
            ClickCount++;
        }, TrickleDown.TrickleDown);
 
        panel.visualTree.RegisterCallback<PointerUpEvent>(e =>
        {
            CheckResetConditions(e);
        }, TrickleDown.TrickleDown);
    }
 
    private void CheckResetConditions(IPointerEvent e)
    {
        if (e.pointerId != lastPointerId || e.button != lastButton || ((EventBase)e).target != lastTarget ||
            Time.time >= lastTime + doubleClickTime)
            ClickCount = 0;
        lastPointerId = e.pointerId;
        lastButton = e.button;
        lastTarget = ((EventBase)e).target;
        lastTime = Time.time;
    }
}
```
