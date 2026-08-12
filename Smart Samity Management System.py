# =========================================================            print(f"Phone          : {member['phone']}")
            print(f"Payment Method : {member['payment']}")
            print(f"Shares         : {member['shares']}")
            print(
                f"Total Deposit  : "
                f"{member['total_deposit']:.2f} Tk"
            )


    # =====================================================
    # OPTION 2: MONTHLY DEPOSIT
    # =====================================================

    elif option == "2":

        print("\n" + "=" * 60)
        print("                MONTHLY DEPOSIT")
        print("=" * 60)

        month = input("Enter Month: ")

        month_total = 0

        for member in members:

            print(f"\nMember: {member['name']}")

            amount = float(
                input("Enter Deposit Amount: ")
            )

            member["deposits"].append({
                "month": month,
                "amount": amount
            })

            member["total_deposit"] += amount

            month_total += amount

        total_collection += month_total

        print("\nMonthly Collection Successful!")

        print(
            f"Collection for {month}: "
            f"{month_total:.2f} Tk"
        )

        print(
            f"Total Collection: "
            f"{total_collection:.2f} Tk"
        )


    # =====================================================
    # OPTION 3: COLLECTION SUMMARY
    # =====================================================

    elif option == "3":

        print("\n" + "=" * 75)
        print("                  COLLECTION SUMMARY")
        print("=" * 75)

        print(
            f"{'ID':<5}"
            f"{'Name':<18}"
            f"{'Payment':<12}"
            f"{'Shares':<8}"
            f"{'Deposit':<15}"
        )

        print("-" * 75)

        for member in members:

            print(
                f"{member['id']:<5}"
                f"{member['name']:<18}"
                f"{member['payment']:<12}"
                f"{member['shares']:<8}"
                f"{member['total_deposit']:<15.2f}"
            )

        print("-" * 75)

        print(
            f"TOTAL COLLECTION: "
            f"{total_collection:.2f} Tk"
        )


    # =====================================================
    # OPTION 4: INVESTMENT MANAGEMENT
    # =====================================================

    elif option == "4":

        print("\n" + "=" * 60)
        print("               INVESTMENT MANAGEMENT")
        print("=" * 60)

        if total_collection == 0:

            print(
                "\nNo money has been collected yet."
            )

        else:

            investment_amount = float(
                input("Enter Investment Amount: ")
            )

            while investment_amount > total_collection:

                print(
                    "Investment cannot be greater "
                    "than total collection."
                )

                investment_amount = float(
                    input("Enter Investment Amount: ")
                )

            print("\nEnter Investment Result")

            print(
                "Positive number = Profit"
            )

            print(
                "Negative number = Loss"
            )

            profit_loss = float(
                input("Enter Profit/Loss: ")
            )

            investment_done = True

            if profit_loss > 0:

                print(
                    f"\nInvestment Profit: "
                    f"{profit_loss:.2f} Tk"
                )

            elif profit_loss < 0:

                print(
                    f"\nInvestment Loss: "
                    f"{abs(profit_loss):.2f} Tk"
                )

            else:

                print("\nNo Profit, No Loss.")


    # =====================================================
    # OPTION 5: PROFIT/LOSS DISTRIBUTION
    # =====================================================

    elif option == "5":

        print("\n" + "=" * 70)
        print("              PROFIT/LOSS DISTRIBUTION")
        print("=" * 70)

        if not investment_done:

            print(
                "\nPlease enter investment information first."
            )

        else:

            total_shares = 0

            for member in members:

                total_shares += member["shares"]

            print(
                f"\nTotal Shares: {total_shares}"
            )

            for member in members:

                ratio = (
                    member["shares"] / total_shares
                )

                member_profit_loss = (
                    profit_loss * ratio
                )

                member["profit_loss"] = (
                    member_profit_loss
                )

                member["final_amount"] = (
                    member["total_deposit"]
                    + member_profit_loss
                )

                print("\n---------------------------------------")

                print(
                    f"Member: {member['name']}"
                )

                print(
                    f"Shares: {member['shares']}"
                )

                print(
                    f"Deposit: "
                    f"{member['total_deposit']:.2f} Tk"
                )

                if member_profit_loss > 0:

                    print(
                        f"Profit: "
                        f"{member_profit_loss:.2f} Tk"
                    )

                elif member_profit_loss < 0:

                    print(
                        f"Loss: "
                        f"{abs(member_profit_loss):.2f} Tk"
                    )

                else:

                    print("Profit/Loss: 0 Tk")

                print(
                    f"Final Amount: "
                    f"{member['final_amount']:.2f} Tk"
                )


    # =====================================================
    # OPTION 6: INDIVIDUAL MEMBER ACCOUNT
    # =====================================================

    elif option == "6":

        print("\n" + "=" * 60)
        print("                MEMBER ACCOUNT")
        print("=" * 60)

        member_id = int(
            input("Enter Member ID: ")
        )

        found = False

        for member in members:

            if member["id"] == member_id:

                found = True

                print("\n---------------------------------------")

                print(
                    f"Member ID      : "
                    f"{member['id']}"
                )

                print(
                    f"Name           : "
                    f"{member['name']}"
                )

                print(
                    f"Phone          : "
                    f"{member['phone']}"
                )

                print(
                    f"Payment Method : "
                    f"{member['payment']}"
                )

                print(
                    f"Shares         : "
                    f"{member['shares']}"
                )

                print("\nDeposit History:")

                if len(member["deposits"]) == 0:

                    print("No deposit yet.")

                else:

                    for deposit in member["deposits"]:

                        print(
                            f"{deposit['month']} : "
                            f"{deposit['amount']:.2f} Tk"
                        )

                print(
                    f"\nTotal Deposit: "
                    f"{member['total_deposit']:.2f} Tk"
                )

                print(
                    f"Profit/Loss: "
                    f"{member['profit_loss']:.2f} Tk"
                )

                print(
                    f"Final Amount: "
                    f"{member['final_amount']:.2f} Tk"
                )

        if not found:

            print("\nMember not found!")


    # =====================================================
    # OPTION 7: FINAL REPORT
    # =====================================================

    elif option == "7":

        print("\n" + "=" * 70)
        print("                 FINAL SAMITY REPORT")
        print("=" * 70)

        total_shares = 0

        for member in members:

            total_shares += member["shares"]

        final_fund = (
            total_collection + profit_loss
        )

        print(
            f"\nTotal Members       : {len(members)}"
        )

        print(
            f"Total Collection    : "
            f"{total_collection:.2f} Tk"
        )

        print(
            f"Investment Amount   : "
            f"{investment_amount:.2f} Tk"
        )

        if profit_loss > 0:

            print(
                f"Total Profit        : "
                f"{profit_loss:.2f} Tk"
            )

        elif profit_loss < 0:

            print(
                f"Total Loss          : "
                f"{abs(profit_loss):.2f} Tk"
            )

        else:

            print(
                "Total Profit/Loss   : 0 Tk"
            )

        print(
            f"Total Shares        : "
            f"{total_shares}"
        )

        print(
            f"Final Samity Fund   : "
            f"{final_fund:.2f} Tk"
        )

        print("\nMember-wise Report")

        print("-" * 70)

        for member in members:

            print(
                f"{member['id']}. "
                f"{member['name']} | "
                f"Deposit: "
                f"{member['total_deposit']:.2f} | "
                f"Shares: {member['shares']} | "
                f"Profit/Loss: "
                f"{member['profit_loss']:.2f} | "
                f"Final: "
                f"{member['final_amount']:.2f}"
            )


    # =====================================================
    # OPTION 8: EXIT
    # =====================================================

    elif option == "8":

        print("\n" + "=" * 60)
        print("Thank you for using Samity Management System.")
        print("=" * 60)

        break


    # =====================================================
    # INVALID OPTION
    # =====================================================

    else:

        print(
            "\nInvalid choice! "
            "Please select 1 to 8."
        )
