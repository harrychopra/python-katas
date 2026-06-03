def who_won(game_board: list[list[int]]) -> int:
    # player_1 = player_2 = 0
    # for row in game_board:
    #     for val in row:
    #         if val == 1:
    #             player_1 += 1
    #         elif val == 2:
    #             player_2 += 1

    player_1 = sum(row.count(1) for row in game_board)
    player_2 = sum(row.count(2) for row in game_board)

    if player_1 > player_2:
        return 1
    if player_2 > player_1:
        return 2
    else:
        return 0
