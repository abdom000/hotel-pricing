# Diagrams

Six pictures of what docs/01 to docs/12 describe in words. When a picture and a document differ, the document is right.

Blue means built and tested. A dashed line means not built yet, or not used yet. The state is 2026-12-17.

## 1. What the website does

![The administrator adds an event, the website calculates a price for every day, and the manager decides](diagrams/1-what-it-does.svg)

The solid parts work today: seasons and holidays are loaded, every price is calculated, and the manager sees the calendar. Invented events take the place of steps 1 to 3 until those are built.

Source: [docs/03](03-scenarios.md), S1, S2 and S5; [docs/12](12-generation-plan.md), "Not in this slice".

## 2. From a day to a price

![Points for the season, the holidays and the events give a level, and the level changes the base price](diagrams/2-price.svg)

The points and the percentages are starting values, not measured results (ADR-008). The four days come from the sample data that was loaded on 2026-12-17. On another computer the invented events are on other days, because `make sample` counts from today.

Source: [docs/06](06-domain-model.md), "Demand score" and "Recommended price".

## 3. The parts of the application

![The browser asks the server, and the server uses the database](diagrams/3-parts.svg)

An arrow between two modules means "uses". Pricing will also use Events directly, when an administrator can confirm an event.

Source: [docs/09](09-architecture.md), "Two applications" and "Modules"; [docs/11](11-contracts.md), "The container".

## 4. What happens when a manager opens the calendar

![The browser signs in, asks for the room types and asks for the calendar](diagrams/4-calendar.svg)

Time runs from top to bottom. No recommended price is stored: the server calculates all 365 days again for every request.

Source: [docs/11](11-contracts.md), OP-1, OP-3 and OP-5; [docs/10](10-security-and-errors.md), "Rules"; [schema-draft.md](schema-draft.md), "What has no table".

## 5. The tables of the database

![Ten tables with eight relations](diagrams/5-tables.svg)

Events, holidays and seasons have no arrow to a hotel, because they belong to the whole city (ADR-003). A manager belongs to one hotel (ADR-004), and an administrator to none.

Source: [schema-draft.md](schema-draft.md); [docs/06](06-domain-model.md), "Relations".

## 6. From specification to code

![Eight steps from the description to the published website](diagrams/6-way-of-work.svg)

Only publishing is still open. It is phase 12 of [the plan](../plans/price-calendar.md).

Source: [docs/12](12-generation-plan.md), "Order of work"; [generation-log.md](generation-log.md).
