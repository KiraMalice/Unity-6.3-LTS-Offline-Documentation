---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/accessibility/accessibility-concepts/fundamentals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/accessibility/accessibility-concepts/fundamentals.html"
source_sha256: 2368d512f15fd6e3225f4142f8d1c8e403ea06226510069442a6fe2848d31ac4
---

# Accessibility fundamentals

Understand disability categories, assistive technologies, universal design principles, and the human, legal, and business case for building accessible experiences.

## Disability and access

Disability arises from mismatched interactions between a person’s abilities and their environment.

Disability is a natural part of the human experience. Disabilities can be permanent, temporary, or situational, and they affect people of all ages, backgrounds, and abilities.

Most disabilities are invisible (for example, chronic pain, cognitive differences, or hearing loss), and many people experience multiple disabilities simultaneously.

### The primary disability categories

The following table summarizes common disability types and accommodations:

| **Disability type** | **Description** | **Common accommodations** |
| --- | --- | --- |
| **Visual** | Affects how people see or process visual information. Includes blindness, low vision, color blindness, and light sensitivity. | Screen readers, large text sizes, high-contrast modes, alternative color schemes |
| **Auditory** | Affects hearing and sound processing. Includes deafness, hard of hearing, and auditory processing disorders. | Captions, transcripts, visual indicators of important sounds |
| **Motor** | Affects physical movement and control. Includes limited mobility, tremors, repetitive stress injuries, and paralysis. | Switch devices, voice control, eye tracking, modified keyboards |
| **Cognitive** | Affects thinking, learning, and memory. Includes learning disabilities, attention disorders, memory impairments, and processing difficulties. | Clear language, consistent layout and interaction patterns, reduced cognitive load |
| **Speech** | Affects verbal communication. Includes stuttering, aphasia, and other speech impairments. | Text-based communication, speech-generating devices, alternative input methods |

**Note**: Many people experience multiple disabilities simultaneously. Design solutions that work together, not in isolation.

### Common assistive technologies

The following table summarizes common assistive technologies that people with disabilities use to access digital content:

| **Assistive technology** | **Description** | **Examples** |
| --- | --- | --- |
| **Screen readers** | Convert visual content into speech or braille output. They announce visual elements, read text content, and describe interactive controls. | VoiceOver (iOS/macOS), TalkBack (Android), Narrator (Windows), JAWS (Windows), NVDA (Windows) |
| **Screen magnifiers** | Enlarge portions of the screen for users with low vision. Magnification can range from 2× to 16× or higher. | Built-in zoom features on iOS, macOS, Android, and Windows |
| **Switch devices** | Enable control through simple binary inputs activated by hand movement, head position, breath control, or eye blinks. One or two switches can navigate entire interfaces through scanning techniques. | Single-button switches, sip-and-puff devices |
| **Voice control** | Allow hands-free operation. Users speak commands to navigate, select, and manipulate interface elements. | Voice Control (iOS/macOS), Voice Access (Android), Dragon NaturallySpeaking (Windows) |
| **Alternative input devices** | Provide access for users who cannot use standard input methods. | Modified keyboards, trackballs, mouth sticks, eye-gaze systems |

## The importance of accessibility

Accessibility might seem optional or a nice-to-have feature for a minority of users. This is a common misconception. Accessibility intersects three critical domains: human impact, legal compliance, and competitive advantage. Whether you’re shipping games, enterprise applications, or educational software, these principles apply.

### Human impact

According to the [World Health Organization (WHO)](https://www.who.int/news-room/fact-sheets/detail/disability-and-health), an estimated 1.3 billion people experience significant disability. This represents 16% of the world’s population, or 1 in 6 people.

Vision impairment alone affects 2.2 billion people globally [(WHO)](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment).

These numbers represent players, employees, students, and customers who want to engage with your digital experiences.

The following scenarios illustrate how accessibility affects real users:

- A person with ADHD uses text-to-speech to rapidly read long passages of text.
- A veteran with motor impairments plays games using only switch controls.
- A blind gamer navigates a 3D world using audio cues and navigation assists.
- An adult with declining vision relies on high contrast and large text size.

Accessible design removes barriers that prevent users from engaging with digital experiences.

### Legal requirements

**Note**: The following is a general overview for informational purposes only and does not constitute legal advice. Laws and regulations vary by jurisdiction and might change over time. Consult a qualified legal professional regarding your specific compliance obligations.

Accessibility is mandatory in many markets. Non-compliance creates legal and financial risk.

The foundation of most accessibility legislation around the world is the [United Nations Convention on the Rights of Persons with Disabilities (UNCRPD)](https://social.desa.un.org/issues/disability/crpd/convention-on-the-rights-of-persons-with-disabilities-crpd), adopted in 2006 and ratified by 193 countries. Its core aim is to remove barriers for people with disabilities and ensure they can participate fully and equally in all areas of society.

#### United States

[Section 508 of the Rehabilitation Act](https://www.access-board.gov/about/law/ra.html#section-508-federal-electronic-and-information-technology) mandates that federal agencies’ electronic content be accessible. Software developed for US federal agencies or for clients that receive federal funding might require compliance with [Web Content Accessibility Guidelines (WCAG) 2.0](https://www.w3.org/TR/WCAG20) Level AA conformance. Government contracts typically require [VPAT (Voluntary Product Accessibility Template)](https://www.itic.org/policy/accessibility/vpat) documentation. Demonstrating Section 508 compliance is typically required to bid on such contracts.

[The Americans with Disabilities Act (ADA)](https://www.ada.gov/law-and-regs/ada) prohibits discrimination against people with disabilities in all areas of public life. [Title II](https://www.ada.gov/law-and-regs/regulations/title-ii-2010-regulations) covers public-sector organizations, including services and software purchased from their vendors. [Title III](https://www.ada.gov/law-and-regs/regulations/title-iii-regulations) applies to places of public accommodation, which can include websites and applications.

[The 21st Century Communications and Video Accessibility Act (CVAA)](https://www.govinfo.gov/content/pkg/PLAW-111publ260/pdf/PLAW-111publ260.pdf) requires accessibility for communication services (including electronic messaging, Voice over Internet Protocol, and video conferencing), which might include features in games and applications.

#### European Union

Through its [Strategy for the Rights of Persons with Disabilities 2021–2030](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030_en), the European Union is committed to a barrier-free Europe and to empowering persons with disabilities so they can enjoy their rights and participate fully in society and economy.

Under [the European Accessibility Act (EAA)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0882), customer-facing digital products sold in the EU are generally expected to meet the [EN 301 549](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf) standard. This aligns with [WCAG 2.1](https://www.w3.org/TR/WCAG21) Level AA requirements but provides additional clauses that cover a broader range of products and services beyond websites and mobile apps.

### Business benefits

Accessible design creates better experiences for everyone, not just users with disabilities:

- Captions help commuters on silent trains and parents with sleeping babies.
- Keyboard navigation speeds up power users.
- Clear language reduces cognitive load for non-native speakers and tired professionals.
- Voice control enables hands-free cooking tutorials and exercise apps.

Beyond improved usability, accessible products offer measurable business advantages:

- Broader market reach: The global disability market controls $18.3 trillion in disposable income [(Return on Disability Group)](https://www.rod-group.com/wp-content/uploads/2024/09/The-Global-Economics-of-Disability-2024-The-Return-on-Disability-Group-September-24-2024.pdf). Accessible products capture this market.
- Increased app store discoverability: Implementing and declaring accessibility support increases visibility in digital storefronts. Many platforms actively promote accessible apps through dedicated collections and featured listings.
- Enhanced reputation: Companies known for accessibility can attract a wider range of customers. Accessibility leadership can boost brand perception and recognition.
- Reduced support costs: Clear labels, logical navigation, and predictable interactions reduce user errors and support burden.

## Accessible game development

Accessible games can win awards and sell better due to an expanded market reach.

Games can implement accessibility in the following ways:

- Subtitles for dialog and closed captions for sound effects
- Screen reader support for menus and UI
- Customizable controls for motor impairments
- Visual and audio customization options
- Difficulty adjustments and assist modes
- Text chat alternatives for voice communication

Accessibility features often enable new gameplay possibilities. What you build for accessibility frequently improves the experience for players without disabilities.

## Universal design principles

Universal design creates experiences that work for everyone. These principles guide accessible development:

- Equitable use: Design works for people with diverse abilities.
- Flexibility: Accommodate individual preferences and abilities.
- Simple and intuitive: Easy to understand regardless of experience.
- Perceptible information: Communicate effectively to all senses.
- Tolerance for error: Minimize hazards and adverse consequences.
- Low physical effort: Use efficiently with minimal fatigue.
- Size and space: Provide appropriate size and space for use.

Apply these principles from your first design decision through the final testing.

## WCAG 2.2: The compliance baseline

[Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22) is the international standard for digital accessibility and the starting point for most accessibility standards worldwide. In many jurisdictions, Level AA conformance is commonly referenced as the baseline in accessibility legislation.

WCAG organizes around four [principles](https://www.w3.org/WAI/fundamentals/accessibility-principles):

- Perceivable: Users must be able to perceive information.
  - Provide text alternatives for non-text content.
  - Create content that adapts to different presentations.
  - Make it easier to see and hear content.
- Operable: Users must be able to operate the interface.
  - Make all functionality keyboard accessible.
  - Give users enough time to read and interact.
  - Don’t design content that causes seizures.
  - Help users navigate and find content.
- Understandable: Users must understand the interface.
  - Make text readable and understandable.
  - Make content appear and operate predictably.
  - Help users avoid and correct mistakes.
- Robust: Content must work with current and future technologies.
  - Maximize compatibility with assistive technologies.

## Accessibility and innovation

When you solve for the edges, you discover solutions that are helpful for everyone. The curb cut (the sloped transition from sidewalk to street) was designed for wheelchair users. Now, it benefits delivery workers with carts, parents with strollers, travelers with luggage, and cyclists. One accessibility solution created convenience for millions.

When you build accessibility into your foundation, you create better experiences for your entire audience. More importantly, you position yourself to discover the next breakthrough feature that nobody knew they needed until you solved for accessibility first.

## Additional resources

- 👥 **Community**: [World Health Organization: Disability and health](https://www.who.int/news-room/fact-sheets/detail/disability-and-health)
- 📚 **Documentation**: [Accessibility module API reference](../../../ScriptReference/UnityEngine.AccessibilityModule.md)
