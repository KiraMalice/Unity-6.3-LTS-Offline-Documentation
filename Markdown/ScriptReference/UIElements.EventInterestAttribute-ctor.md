---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventInterestAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventInterestAttribute-ctor.html"
source_sha256: 2047b02c0e11628e3284169517da83187da5af4fb64e37f91554180b9cb68638
---

# EventInterestAttribute Constructor

## Declaration

```csharp
public EventInterestAttribute(params Type[] eventTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventTypes | The affected method is guaranteed to be invoked if the incoming event has any of the specified types in this argument. |

### Description

Use this constructor when the affected method uses only specific event types that can easily be determined
at compile time.
Multiple [EventInterestAttribute](UIElements.EventInterestAttribute.md) can be used on the same method to add more type interests.

---

## Declaration

```csharp
public EventInterestAttribute(UIElements.EventInterestOptions interests);
```

### Parameters

| Parameter | Description |
| --- | --- |
| interests | The affected method is guaranteed to be invoked if the incoming event has any of the specified types in this argument. |

### Description

Use this constructor when the affected method treats events in a general, non type-specific manner.
See [EventInterestOptions](UIElements.EventInterestOptions.md) for more information on the available argument values.
