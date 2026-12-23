---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.SystemGestureDeferMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.SystemGestureDeferMode.html"
source_sha256: 8755d203af8b6b5a1d6370a69c24ad252b195a51e2c3beba70957ef09e3e679d
---

# SystemGestureDeferMode

enumeration

## Declaration

```csharp

```

### Description

Bit-mask used to control the deferring of system gestures on iOS.

On iPhone X the home button is implemented as a system gesture (swipe up from the lower edge of the screen).
Other gestures are implemented as swipes from other screen edges.
Note, this may interfere with games that use swipes as an interaction method.
This bit-mask specifies which screen edge gestures the system defers to the second swipe.
If deferring is enabled on a specific screen edge, the first swipe is ignored and provides a way to reduce unwanted interactions with the App.
Note that iOS Human interface guidelines do not recommend enabling this behavior as it may confuse users.

### Properties

| Property | Description |
| --- | --- |
| [None](iOS.SystemGestureDeferMode.None.md) | Disables gesture deferring on all edges. |
| [TopEdge](iOS.SystemGestureDeferMode.TopEdge.md) | Identifies top screen edge. |
| [LeftEdge](iOS.SystemGestureDeferMode.LeftEdge.md) | Identifies left screen edge. |
| [BottomEdge](iOS.SystemGestureDeferMode.BottomEdge.md) | Identifies bottom screen edge. |
| [RightEdge](iOS.SystemGestureDeferMode.RightEdge.md) | Identifies right screen edge. |
| [All](iOS.SystemGestureDeferMode.All.md) | Identifies all screen edges. |
