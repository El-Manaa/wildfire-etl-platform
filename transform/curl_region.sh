#!/bin/bash

is_float() {
  [[ "$1" =~ ^-?[0-9]+(\.[0-9]+)?$ ]]
}

nominatim_reverse(){
  if is_float $1 && is_float $2; then
    local url="https://nominatim.openstreetmap.org/reverse?lat=$1&lon=$2&format=jsonv2&accept-language=en"
    local res
    res=`curl -Z "$url"`
    echo $res | jq '.address | {country_code, country, state}'
    sleep 2
  fi
  
}


photon_reverse(){
  local url="https://photon.komoot.io/reverse?lon=$2&lat=$1&lang=en&layer=state&radius=5"
  if is_float $1 && is_float $2; then
    local res
    res=`curl -Z -v "$url"`
    echo $res
    echo $res | jq '.features[0].properties | {state, country, countrycode}'
  fi
}

# photon_reverse $1 $2
nominatim_reverse $1 $2
