/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

// plane imports
import type { TFilterProperty, TSupportedOperators } from "@plane/types";
import { EQUALITY_OPERATOR } from "@plane/types";
// local imports
import type { TCreateFilterConfigParams, IFilterIconConfig } from "../../../rich-filters";
import { createFilterConfig, getSingleSelectConfig, createOperatorConfigEntry } from "../../../rich-filters";

const IS_ESCALATED_OPTIONS = [
  { key: "true", label: "Yes", value: true },
  { key: "false", label: "No", value: false },
];

export type TCreateIsEscalatedFilterParams = TCreateFilterConfigParams & IFilterIconConfig<boolean>;

export const getIsEscalatedSingleSelectConfig = (
  params: TCreateIsEscalatedFilterParams,
  singleValueOperator: TSupportedOperators
) =>
  getSingleSelectConfig<{ key: string; label: string; value: boolean }, string, boolean>(
    {
      items: IS_ESCALATED_OPTIONS,
      getId: (item) => item.key,
      getLabel: (item) => item.label,
      getValue: (item) => item.key,
      getIconData: (item) => item.value,
    },
    {
      singleValueOperator,
      ...params,
    },
    {
      getOptionIcon: params.getOptionIcon,
    }
  );

export const getIsEscalatedFilterConfig =
  <P extends TFilterProperty>(key: P) =>
  (params: TCreateIsEscalatedFilterParams) =>
    createFilterConfig<P>({
      id: key,
      label: "Is Escalated",
      ...params,
      icon: params.filterIcon,
      supportedOperatorConfigsMap: new Map([
        createOperatorConfigEntry(EQUALITY_OPERATOR.EXACT, params, (updatedParams) =>
          getIsEscalatedSingleSelectConfig(updatedParams, EQUALITY_OPERATOR.EXACT)
        ),
      ]),
    });
