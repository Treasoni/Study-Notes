**Matter 1.4 is a meaningful update, but its version number is not a guarantee that every smart-home platform supports every feature.** The release adds more practical foundations for multi-platform homes—better multi-admin setup, stronger Thread infrastructure, and models for solar, batteries, EV charging, heat pumps and other energy equipment. What you can actually use, however, still depends on the device type, transport, controller, app and manufacturer.

That distinction matters as of August 18, 2026. Matter 1.4 was released on November 7, 2024; Matter 1.4.2 followed, Matter 1.5 is already reflected in some platform documentation, and the Connectivity Standards Alliance has announced Matter 1.6. The sensible buying rule is therefore simple: **buy for the exact device and feature combination, not for the Matter version printed on the box.**

## What Matter 1.4 actually changes

The Connectivity Standards Alliance describes Matter 1.4 as an expansion of the standard’s practical scope, especially around multi-admin homes, network infrastructure and energy management. Its announcement covers [Enhanced Multi-Admin, Home Routers and Access Points, new energy-management capabilities, occupancy sensing, mounted load control and battery-device behavior](https://csa-iot.org/newsroom/matter-1-4-enables-more-capable-smart-homes/).

### Enhanced Multi-Admin

The goal is to make it easier to place one device in several ecosystems. Instead of manually sharing every product with each platform, a compatible setup could use a single consent action to make devices available elsewhere.

That is an intended workflow, not a universal promise. Enhanced Multi-Admin is optional, and both the platform and manufacturer must implement the relevant behavior. A Matter device will not automatically appear in Apple Home, Google Home, Alexa, SmartThings and Home Assistant merely because it carries a Matter logo.

### Home Routers and Access Points

Matter 1.4 introduces the HRAP category: certified home routers and access points that can combine Wi-Fi access-point functions with Thread Border Router capability and Thread-credential management.

The practical aim is to reduce the collection of fragmented, parallel Thread networks that can arise when different ecosystems each bring their own border router. HRAP does not mean that every existing router with a Thread radio is automatically an HRAP, nor does adding multiple border routers guarantee that all Thread devices will operate on one unified network.

### Energy management

Matter 1.4 expands the standard’s device models and controls for:

- Solar inverters and arrays
- Home batteries and energy-storage systems
- Heat pumps
- Water heaters
- Electric-vehicle supply equipment
- Thermostat schedules and presets
- Flexible-load scheduling and device energy-management modes

This is important infrastructure, but it is not a complete home-energy service. Matter can define interoperable data and controls; it does not automatically provide utility-rate integration, demand-response enrollment, an energy dashboard, financial savings or compatibility with a particular inverter, battery, charger or utility program.

### More accurate loads and sensing

Mounted On/Off and Dimmable Load Control are designed to model fixed in-wall switches and their connected loads more accurately. That matters for installations involving fans, lighting circuits and non-smart appliances controlled by a smart switch.

Matter 1.4 also expands occupancy-sensing support for radar, vision and ambient-sensing inputs, with more configurable sensitivity and event/history behavior. It does not by itself provide person recognition or advanced presence intelligence; those remain product- and platform-dependent.

For battery devices, Long Idle Time and Check-In behavior are intended to improve reliability and battery life for sensors, buttons and switches. Actual battery performance still depends on reporting intervals, radio design, firmware and network conditions.

## The support matrix: what “supports Matter” does—and does not—tell you

The table below separates protocol support from the features a consumer can actually expect. “Not publicly verified” means the cited public material does not establish the claim; it does not prove that a feature is unavailable.

| Capability | Apple Home | Google Home | Amazon Alexa | Samsung SmartThings | Home Assistant |
|---|---|---|---|---|---|
| Matter controller | Supported in Apple’s Matter ecosystem; exact category support varies. | Supported through Google Home hubs. | Supported through compatible Echo devices. | Matter is supported, but exact 1.4 coverage is not publicly verified here. | Supported through the Matter integration. |
| Matter commissioning | Supported for compatible Matter products. | Supported; Google says a Matter hub is required for setup, control and remote operation. | Supported for compatible device types. | Supported for compatible products. | Supported, but local-network configuration is important. |
| Matter over Wi-Fi | Supported for compatible products. | Supported. | Supported on compatible Echo devices. | Supported, with exact product coverage varying. | Supported. |
| Matter over Thread | Requires a compatible Thread Border Router. | Requires a hub with Thread Border Router capability. | Requires a Thread-capable Echo or compatible eero/network arrangement. | Depends on the SmartThings hub and product configuration. | Supported with a suitable Thread Border Router and correct setup. |
| Thread Border Router availability | HomePod mini, HomePod (2nd generation) and certain Apple TV 4K models are listed in Home Assistant’s Thread documentation. | Google lists Google TV Streamer (4K), Nest Hub (2nd generation), Nest Hub Max, Nest Wifi Pro and Google Home Speaker (2026) among relevant hub hardware; capabilities can vary by model, firmware and geography. | Thread-enabled Echo and eero products can act as border routers, according to Amazon’s documentation. | Exact current hardware coverage is not publicly verified here. | Third-party border routers can be used; Home Assistant’s own border-router integration is described as work in progress. |
| Enhanced Multi-Admin | General multi-ecosystem Matter compatibility exists; full Enhanced Multi-Admin behavior is not publicly verified here. | Not publicly verified as a complete user-facing 1.4 workflow. | Not publicly verified as a complete user-facing 1.4 workflow. | Not publicly verified. | Can participate in multi-admin Matter arrangements, but the exact workflow depends on the other controller and device. |
| Matter 1.4 energy device types | Full solar, battery, heat-pump, water-heater and EVSE coverage is not publicly verified. | Google’s hub list does not establish full support for these Matter 1.4 energy types. | Amazon documents support for a subset of Matter 1.5 and earlier device types; complete Matter 1.4 energy coverage is not established. | Exact coverage is not publicly verified. | Support depends on the Matter integration, device implementation and exposed entities; full 1.4 energy parity is not established. |
| Energy-management automations | Not publicly verified as a complete Matter 1.4 feature set. | Not publicly verified as a complete Matter 1.4 feature set. | Not publicly verified as a complete Matter 1.4 feature set. | Not publicly verified. | Powerful automation is possible, but Matter 1.4 energy-mode parity is not guaranteed. |
| OTA firmware updates | Device and controller dependent. | Device and controller dependent. | Device and controller dependent. | Device and controller dependent. | Possible, but the available update path can depend on the border router; Home Assistant documents limitations when Apple supplies the Thread Border Router. |
| Bridging non-Matter devices | Supported where a compatible bridge exposes them. | Supported through compatible Matter bridges. | Supported through Matter-bridged devices, with potentially different capabilities from native Matter products. | Central to SmartThings’ cross-platform positioning, but exact behavior varies. | Supports integrations and bridges, although bridged devices may not expose every original feature. |
| Local control during internet outages | Can use local Matter communication, but remote access and some services remain separate. | Local operation is possible for supported functions; remote operation and cloud-dependent features are different. | Local behavior depends on device, Alexa implementation and feature. | Depends on the device, hub and automation. | Local control is a major strength, provided the local network and integrations remain available. |
| Matter 1.4.2 or later improvements | Not publicly verified as complete. | Not publicly verified as complete. | Amazon documents a later SDK but explicitly says support covers only a subset of device types. | Not publicly verified. | Version-specific feature parity is not established by the cited documentation. |

This is why a five-logo compatibility chart is inadequate. Certification establishes interoperability at a defined level; it does not guarantee identical controls, scenes, energy dashboards, automations, attributes or update paths in every app.

## What the major platforms actually provide

### Google Home

Google’s support material says Matter devices require a Matter hub for setup, control and remote operation. Thread devices additionally need a hub with a Thread Border Router. Google’s device list identifies [Google TV Streamer (4K), Nest Hub (2nd generation), Nest Hub Max, Nest Wifi Pro and Google Home Speaker (2026)](https://home.google.com/explore-devices/) as relevant Matter hub hardware, with only some models offering built-in Thread Border Router capability.

That is useful evidence for controller and transport support, but it is not evidence of full Matter 1.4 energy support or Enhanced Multi-Admin behavior. Before buying a solar, battery, heat-pump or EV product, check whether Google Home exposes the exact device type, attributes and automation triggers you need. Firmware, geography and product category can also change the result.

### Amazon Alexa

Amazon’s documentation provides an important warning against version-number shorthand. It says compatible Echo devices support the Matter 1.5 SDK, while supporting only a subset of Matter 1.5 and earlier device types. Alexa supports Matter over Wi-Fi and Thread, and Amazon says Thread-enabled Echo and eero products can act as Thread Border Routers.

In other words, a newer SDK does not mean complete support for every feature from that release—or every feature from Matter 1.4. Alexa can connect native Matter products and Matter-bridged products, but the controls exposed to users can differ. Confirm the exact device category and advanced feature support rather than relying on “Matter 1.5 SDK” as a blanket compatibility claim.

### Apple Home

Apple provides Matter support through its Home ecosystem, and Apple’s developer documentation covers the platform’s Matter integration. Home Assistant’s Thread documentation lists HomePod mini, HomePod (2nd generation) and certain Apple TV 4K models as Apple Thread Border Router devices usable in cross-platform Thread setups.

That establishes a credible Apple Matter and Thread foundation, but it does not establish full Apple Home parity with every Matter 1.4 energy model. Apple Home may also present a device through a simpler control surface than the attributes available in the underlying Matter specification. Treat support for categories, scenes, sensors, energy data and multi-admin workflows separately.

### Samsung SmartThings

SmartThings is a major participant in the Matter ecosystem, but the available authoritative material does not provide a current, complete feature matrix for Matter 1.4 in this comparison. Its participation is not proof that every Matter 1.4 device type, energy cluster or automation mode is exposed in the SmartThings app.

For a SmartThings purchase, verify the exact hub, device category, required bridge, local-execution behavior and automation capabilities. If the product is an energy device, confirmation from both the manufacturer and SmartThings is especially important.

### Home Assistant

Home Assistant offers the most flexible route for advanced local automation, but it also exposes the complexity that commercial platforms often hide. Its [Matter documentation](https://www.home-assistant.io/integrations/matter/) emphasizes local IPv6 and mDNS. VLANs, multicast filtering, broken IGMP snooping, client isolation and overly complex segmentation can prevent commissioning or discovery.

Home Assistant can work with third-party Thread Border Routers. Home Assistant Connect ZBT-1, ZBT-2 and Yellow use their radios for Zigbee out of the box; enabling Thread requires additional manual steps, and Home Assistant’s own Thread-border-router integration is still described as work in progress in its [Thread documentation](https://www.home-assistant.io/integrations/thread/).

There is also an update-path edge case: Home Assistant documents that OTA updates may fail when a device is using an Apple Thread Border Router. Adding a Home Assistant-based border router can provide a workaround. The lesson is not that Apple or Home Assistant is universally better; it is that Matter’s surrounding infrastructure still affects the experience.

## Thread and the home network still decide whether Matter feels reliable

### Controller versus Thread Border Router

A Matter controller commissions and controls devices. A Thread Border Router connects the Thread mesh to the rest of the IP network. They can be built into the same product, but they are different roles.

A Wi-Fi-only Matter hub can handle Wi-Fi Matter products without necessarily handling Thread products. A Thread Matter device needs a Thread Border Router, and the ecosystem may also require a compatible controller. Always check both requirements.

### Wi-Fi Matter versus Thread Matter

Wi-Fi is generally appropriate for powered devices that need higher bandwidth. Thread is a low-power mesh protocol suited to many sensors, buttons and battery devices. Matter can use either, but buying a Thread product without already having a suitable border router can turn a seemingly simple installation into a hardware and setup project.

### Multiple Thread networks

Matter 1.4’s HRAP concept is intended to make Thread credentials and infrastructure less fragmented. It does not automatically merge every existing ecosystem-managed Thread network. Homes with Apple, Google, Alexa and third-party border routers may still need careful planning.

### IPv6, mDNS and VLANs

Matter discovery and commissioning rely heavily on local IPv6 and mDNS. A flat residential network is usually easier to troubleshoot than a segmented enterprise-style setup. Multicast suppression, client isolation, mesh-node quirks and incorrect IGMP snooping can make a device disappear even when its Matter QR code is valid.

If commissioning fails, check the network before assuming the device is defective:

- Confirm that the phone, controller and device are on compatible local networks.
- Verify that IPv6 is available where required.
- Check that mDNS and multicast are not blocked between relevant segments.
- Temporarily test commissioning on a simpler network configuration.
- Confirm whether the device is Wi-Fi or Thread and whether a Thread Border Router is present.
- After setup, test local control, remote control and firmware updates separately.

## Energy management is promising—but not yet a simple buying category

Matter 1.4’s energy work is one of its most consequential ideas. A standard way to describe solar production, stored energy, EV charging, heat pumps, water heaters, thermostat schedules and flexible loads could eventually let products coordinate without every manufacturer inventing a private integration.

Today, that should be viewed as a foundation rather than a turnkey energy-management system. A Matter-compatible inverter may still require its own cloud account. A battery may expose measurements but not dispatch controls. An EV charger may support basic charging state but not utility demand response. A platform may show a device while omitting the attributes needed for meaningful automation.

Before buying an energy product, verify all of these separately:

- Whether the product is Matter-certified rather than merely advertised as “works with Matter.”
- The exact Matter device type and feature set.
- Whether the platform can display the measurements you need.
- Whether schedules, presets and flexible-load controls are exposed.
- Whether utility tariffs, demand response and export limits are supported independently.
- Whether a vendor hub or cloud account remains necessary.
- Whether updates arrive through Matter, the vendor app or a particular controller.

## Should you buy Matter devices now?

### For lights, plugs, switches and ordinary sensors

Usually yes, provided you verify the transport and controller you already own. These are among the most practical Matter categories, especially when local control and the option to change ecosystems matter more than advanced vendor-specific features.

### For an Apple-first home

Matter is reasonable if you already have compatible Apple home hardware and want supported lights, plugs, locks, sensors or switches. Be cautious with advanced energy devices and do not assume every Matter attribute will appear in Apple Home.

### For a Google-first home

Choose a listed Google Matter hub, and choose a Thread-capable model if you plan to use Thread devices. Google’s hardware list is useful for identifying the required infrastructure, but it does not prove full Matter 1.4 energy or Enhanced Multi-Admin support.

### For an Alexa-first home

Check the exact Echo model and device category. Amazon’s documentation is explicit that SDK support covers only a subset of device types, so “supports Matter 1.5 SDK” should not be read as complete Matter 1.4 or 1.5 feature parity.

### For a mixed-platform household

Matter is attractive because it can reduce vendor lock-in, but Enhanced Multi-Admin must be supported by the specific product and platforms. Test sharing, control, scenes and updates before standardizing on a large installation.

### For Home Assistant power users

Matter can provide a strong local-control foundation, but plan the network first. A suitable Thread Border Router, working IPv6 and mDNS, sensible VLAN rules and a deliberate firmware-update strategy are more important than the logo on the packaging.

### For solar, batteries, EV charging or heat pumps

Buy cautiously. Treat Matter compatibility as a useful starting requirement, then verify the manufacturer, platform, utility and automation support for the exact model. Matter 1.4 does not guarantee lower bills or coordinated energy optimization.

## How to evaluate a Matter product before buying

**Find the certification claim.**Look for Matter certification, not just a vague “smart home compatible” statement.**Identify the transport.**Confirm whether it uses Matter over Wi-Fi, Matter over Thread or both.**Check the device type.**A platform may support Matter generally while omitting the particular type you want.**Confirm infrastructure.**Thread products need a Thread Border Router; some products still need a vendor hub for full functionality.**Read the feature list.**Check scenes, energy data, schedules, presets, occupancy attributes and advanced controls separately.**Check multi-admin behavior.**Do not assume adding the device to a second ecosystem preserves every feature.**Understand updates.**Determine whether OTA firmware updates work through your chosen controller or only through the manufacturer’s app.**Test cloud independence.**Ask what remains available if the vendor cloud or internet connection is unavailable.**Check the network.**For Thread and Home Assistant in particular, confirm IPv6, mDNS and multicast behavior before scaling up.

## Why Matter 1.4 remains relevant even though newer releases exist

Matter 1.4 is no longer the newest release. The Alliance’s [Matter 1.4.2 update](https://csa-iot.org/newsroom/matter-1-4-2-enhancing-security-and-scalability-for-smart-homes/) added backward-compatible improvements involving security, Wi-Fi-only commissioning, scenes, reporting, endpoint IDs, robot-vacuum behavior and network requirements. The Alliance later announced [Matter 1.6](https://csa-iot.org/newsroom/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/), with further additions including thermostat suggestions, capability and limit communication, security-sensor history, unmounted alarm state and partitioned certificate-revocation lists.

That does not make Matter 1.4 obsolete. Its HRAP, multi-admin and energy-management ideas remain relevant to products and infrastructure being designed around the standard. But the release history reinforces the central warning: a later SDK or certification version is not a complete feature bundle. Always ask which device types and controls are actually implemented.