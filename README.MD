# Binance Trading Application


![Logo GitHub](https://purple-fresh-alpaca-332.mypinata.cloud/ipfs/QmQNwWmhduRvpmiTTSbhzdbC5x3EpW5mBhH7zK2CxMbkmP)


## Introduction

This trading application is designed to interact with the Binance API,
allowing users to buy and sell the PEPE/USDT token or a pair of their choice.
With an intuitive terminal interface, users can execute market and limit orders, manage open orders, and monitor their account information in real time.
This application is particularly useful for those who want to automate the trading process and have more direct control over their trades.



## Dependencies

To run this application, you must install the following dependencies:

- `python-binance`: Library for interacting with the Binance API.
- `python-dotenv`: To load environment variables from an `.env` file.
- `colorama`: For color management and text styling in the terminal interface.

You can install these dependencies using pip:

```bash

pip install python-binance python-dotenv colorama

```



## Binance API
Create `.env` file
Enter the Public Key and Private Key:

```bash

BINANCE_API_KEY=
BINANCE_API_SECRET=

```

### Token Pair
You can edit the token pair directly in the `main.py` file.
When changing the token pair, for example, switching from `PEPEUSDT` (PEPE) to another,
you must also update the references in the interface and components to correctly display the name of the new token in the pair.

```bash

symbol = 'PEPEUSDT' # Choose Token Pair

```



### Program Description

The application is organized into modules, each responsible for different functions:

# main.py:
The application's main entry point. It manages the main loop of the user interface and coordinates the various trading operations, including order and commission management.

# trading_logic.py:
Contains the logic for performing trading operations, such as sending buy and sell orders, managing trading information, and calculating profits.

# open_orders.py:
Manages open orders, allowing users to view and cancel orders.

# terminal_ui.py:
Provides terminal interface functionality, managing user input and displaying information.

# fee_calculator.py:
Calculates transaction fees and the total cost based on the payment options selected by users.

### Features

The app allows users to:

View account information, including USDT and PEPE balance.
Get the current PEPE token price.
Consult the order book and view open orders.
Execute market and limit orders to buy and sell PEPE.
Choose your fee payment method (in BNB or token).
Cancel specific orders or all open orders.

## Capabilities

This trading app offers a simple and intuitive way to interact with Binance.
With the ability to manage buy and sell orders in real time, monitor your balance, and view detailed order information, it is an invaluable tool for anyone looking to trade PEPE on Binance.
Whether you are an experienced trader or a beginner, this app provides the features you need to manage your trading operations effectively and efficiently.
