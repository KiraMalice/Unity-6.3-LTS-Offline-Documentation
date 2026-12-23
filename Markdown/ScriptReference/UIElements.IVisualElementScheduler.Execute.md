---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IVisualElementScheduler.Execute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IVisualElementScheduler.Execute.html"
source_sha256: 295814954158bee226ee6d429aa3ed58297ad537b85042b1a636ea266221435d
---

# [IVisualElementScheduler](UIElements.IVisualElementScheduler.md).Execute

## Declaration

```csharp
public UIElements.IVisualElementScheduledItem Execute(Action<TimerState> timerUpdateEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| timerUpdateEvent | The action to be executed. |

### Returns

**IVisualElementScheduledItem**
Reference to the scheduled action.

### Description

Schedule this action to be executed later.

---

## Declaration

```csharp
public UIElements.IVisualElementScheduledItem Execute(Unity.Android.Gradle.Manifest.Action updateEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| updateEvent | The action to be executed. |

### Returns

**IVisualElementScheduledItem**
Reference to the scheduled action.

### Description

Schedule this action to be executed later.
