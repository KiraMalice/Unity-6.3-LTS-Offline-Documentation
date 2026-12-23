---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.ITransitionAnimations.Start.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.ITransitionAnimations.Start.html"
source_sha256: e631625016e4095255a77be53168c3d585bfcb28924b88a8dcd1a42d63aa8684
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ITransitionAnimations](UIElements.Experimental.ITransitionAnimations.md).Start

## Declaration

```csharp
public ValueAnimation<float> Start(float from,
float to,
int durationMs,
Action<VisualElement,float> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<float>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Rect> Start(Rect from,
Rect to,
int durationMs,
Action<VisualElement,Rect> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Rect>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Color> Start(Color from,
Color to,
int durationMs,
Action<VisualElement,Color> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Color>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Vector3> Start(Vector3 from,
Vector3 to,
int durationMs,
Action<VisualElement,Vector3> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Vector3>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Vector2> Start(Vector2 from,
Vector2 to,
int durationMs,
Action<VisualElement,Vector2> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Vector2>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Quaternion> Start(Quaternion from,
Quaternion to,
int durationMs,
Action<VisualElement,Quaternion> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Quaternion>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<StyleValues> Start(UIElements.Experimental.StyleValues from,
UIElements.Experimental.StyleValues to,
int durationMs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Start value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |

### Returns

**ValueAnimation<StyleValues>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<StyleValues> Start(UIElements.Experimental.StyleValues to,
int durationMs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |

### Returns

**ValueAnimation<StyleValues>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<float> Start(Func<VisualElement,float> fromValueGetter,
float to,
int durationMs,
Action<VisualElement,float> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<float>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Rect> Start(Func<VisualElement,Rect> fromValueGetter,
Rect to,
int durationMs,
Action<VisualElement,Rect> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Rect>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Color> Start(Func<VisualElement,Color> fromValueGetter,
Color to,
int durationMs,
Action<VisualElement,Color> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Color>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Vector3> Start(Func<VisualElement,Vector3> fromValueGetter,
Vector3 to,
int durationMs,
Action<VisualElement,Vector3> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Vector3>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Vector2> Start(Func<VisualElement,Vector2> fromValueGetter,
Vector2 to,
int durationMs,
Action<VisualElement,Vector2> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Vector2>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.

---

## Declaration

```csharp
public ValueAnimation<Quaternion> Start(Func<VisualElement,Quaternion> fromValueGetter,
Quaternion to,
int durationMs,
Action<VisualElement,Quaternion> onValueChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fromValueGetter | Callback that provides the initial value. |
| to | End value. |
| durationMs | Duration of the transition in milliseconds. |
| onValueChanged | Callback that applies the interpolated value. |

### Returns

**ValueAnimation<Quaternion>**
The created animation object.

### Description

Starts a transition animation on this VisualElement.
