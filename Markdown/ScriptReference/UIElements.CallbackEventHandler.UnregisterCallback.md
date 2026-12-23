---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.UnregisterCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.UnregisterCallback.html"
source_sha256: 7a1a9780d961489e0200c94fa2aadbde788f67dd048d9f1b0a67adecff3edac1
---

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).UnregisterCallback

## Declaration

```csharp
public void UnregisterCallback(EventCallback<TEventType> callback,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to remove. If this callback was never registered, nothing happens. |
| useTrickleDown | Set this parameter to true to remove the callback from the TrickleDown phase. Set this parameter to false to remove the callback from the BubbleUp phase. |

### Description

Remove callback from the instance.

Additional resources: CallbackEventHandler.RegisterCallback\_1

---

## Declaration

```csharp
public void UnregisterCallback(EventCallback<TEventType> callback,
UIElements.CallbackOptions callbackOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to remove. If this callback was never registered, nothing happens. |
| callbackOptions | Extra properties to set for the callback. Make sure to use the same CallbackOptions.TrickleDown value as was used for registering the callback. |

### Description

Remove callback from the instance.

Additional resources: CallbackEventHandler.RegisterCallback\_1

---

## Declaration

```csharp
public void UnregisterCallback(EventCallback<TEventType,TUserArgsType> callback,
UIElements.TrickleDown useTrickleDown);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to remove. If this callback was never registered, nothing happens. |
| useTrickleDown | Set this parameter to true to remove the callback from the TrickleDown phase. Set this parameter to false to remove the callback from the BubbleUp phase. |

### Description

Remove callback from the instance.

Additional resources: CallbackEventHandler.RegisterCallback\_2

---

## Declaration

```csharp
public void UnregisterCallback(EventCallback<TEventType,TUserArgsType> callback,
UIElements.CallbackOptions callbackOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to remove. If this callback was never registered, nothing happens. |
| callbackOptions | Extra properties to set for the callback. Make sure to use the same CallbackOptions.TrickleDown value as was used for registering the callback. |

### Description

Remove callback from the instance.

Additional resources: CallbackEventHandler.RegisterCallback\_2
